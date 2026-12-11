import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parent.parent


class TerminalIntegration(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.home = Path(self.temp.name)
        self.config = self.home / '.config'
        self.config.mkdir()
        self.starship = self.config / 'starship.toml'
        self.starship.write_text('add_newline = false\n')
        self.bin = self.home / 'bin'
        self.bin.mkdir()
        for tool in ('systemctl', 'qdbus6', 'plasma-changeicons',
                     'plasma-apply-colorscheme', 'gsettings', 'notify-send'):
            self.stub(tool, 'exit 0\n')
        self.stub('konsole', 'exit 0\n')
        self.stub('kreadconfig6', 'cat "$HOME/current-profile" 2>/dev/null || true\n')
        self.stub('kwriteconfig6', '''
if [ "$2" = konsolerc ]; then
    printf '%s\\n' "${@: -1}" > "$HOME/current-profile"
fi
''')
        self.stub('starship', '''
if [ "$1" = init ]; then
    printf 'THEMED_SHELL=%s\\n' "$2"
fi
''')
        self.env = dict(os.environ, HOME=str(self.home), ZDOTDIR=str(self.home),
                        PATH=f'{self.bin}:{os.environ["PATH"]}')
        self.env.pop('STARSHIP_CONFIG', None)
        for rc in ('.bashrc', '.zshrc'):
            (self.home / rc).write_text('USER_RC=kept\n')

    def stub(self, name, script):
        path = self.bin / name
        path.write_text('#!/bin/bash\n' + script)
        path.chmod(0o755)

    def run_command(self, *command):
        return subprocess.run(command, env=self.env, cwd=self.home, check=True,
                              capture_output=True, text=True, timeout=20).stdout

    def test_upgrade_installs_shared_prompt_and_preserves_user_configuration(self):
        profiles = self.home / '.local/share/konsole'
        profiles.mkdir(parents=True)
        for name in ('Helios', 'Lunarpunk'):
            (profiles / f'{name}.profile').write_text('[General]\nCommand=/bin/bash\n')
        self.run_command('bash', str(ROOT / 'install.sh'))
        for name in ('Helios', 'Lunarpunk'):
            self.assertNotIn('Command=', (profiles / f'{name}.profile').read_text())
        for rc in ('.bashrc', '.zshrc'):
            self.assertEqual((self.home / rc).read_text(), 'USER_RC=kept\n')

        active = self.config / 'helios-selene/starship.toml'
        self.assertEqual(active.resolve(), self.config / 'starship-selene.toml')
        for shell in ('bash', 'zsh'):
            if shutil.which(shell):
                output = self.run_command(shell, '-ic', '''
. "$HOME/.config/helios-selene/prompt.sh"
printf '%s\\n' "$USER_RC $THEMED_SHELL $STARSHIP_CONFIG"
''')
                self.assertEqual(output.strip(), f'kept {shell} {active}')
        switcher = self.home / '.local/bin/helios-selene'
        self.run_command(str(switcher), 'helios')
        self.assertEqual(active.resolve(), self.config / 'starship-helios.toml')
        self.assertEqual(self.starship.read_text(), 'add_newline = false\n')

    def test_suite_upgrade_aligns_prompt_with_current_mode(self):
        self.run_command('bash', str(ROOT / 'install.sh'))
        active = self.config / 'helios-selene/starship.toml'
        active.unlink()
        active.symlink_to('../starship-helios.toml')
        (active.parent / 'mode').write_text('selene\n')
        self.run_command('bash', str(ROOT / 'install.sh'))
        self.assertEqual(active.resolve(), self.config / 'starship-selene.toml')

    def test_switcher_respects_custom_and_themed_konsole_profiles(self):
        self.run_command('bash', str(ROOT / 'install.sh'))
        profile = self.home / 'current-profile'
        profile.write_text('Custom.profile\n')
        switcher = self.home / '.local/bin/helios-selene'
        self.run_command(str(switcher), 'helios')
        self.assertEqual(profile.read_text(), 'Custom.profile\n')
        profile.write_text('Helios.profile\n')
        self.run_command(str(switcher), 'selene')
        self.assertEqual(profile.read_text(), 'Lunarpunk.profile\n')


if __name__ == '__main__':
    unittest.main()
