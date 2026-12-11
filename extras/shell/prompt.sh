# Load the optional terminal enhancements in interactive Bash or Zsh.
case "$-" in
  *i*) ;;
  *) return 0 ;;
esac

_helios_selene_init_prompt() {
  local shell config init
  if [ -n "${ZSH_VERSION:-}" ]; then
    shell=zsh
  elif [ -n "${BASH_VERSION:-}" ]; then
    shell=bash
  else
    return 0
  fi

  config="$HOME/.config/helios-selene/starship.toml"
  [ -r "$config" ] || return 0
  command -v starship >/dev/null 2>&1 || return 0
  init=$(command starship init "$shell") || return 0
  export STARSHIP_CONFIG="$config"
  eval "$init"
}

_helios_selene_disk_usage() {
  if [ "$#" -eq 0 ]; then
    command \duf
  else
    command \df "$@"
  fi
}

_helios_selene_init_tools() {
  local bat_command
  local -a find_executable
  if [ -n "${ZSH_VERSION:-}" ]; then
    find_executable=(whence -p)
  else
    find_executable=(type -P)
  fi
  if "${find_executable[@]}" eza >/dev/null 2>&1; then
    alias ls='eza --icons=auto --group-directories-first'
    alias ll='eza -lh --icons=auto --group-directories-first --git --header'
    alias la='eza -lah --icons=auto --group-directories-first --git --header'
    alias lt='eza --tree --level=2 --icons=auto --group-directories-first'
  fi

  if "${find_executable[@]}" bat >/dev/null 2>&1; then
    bat_command=bat
  elif "${find_executable[@]}" batcat >/dev/null 2>&1; then
    bat_command=batcat
  fi
  if [ -n "${bat_command:-}" ]; then
    # Capture the chosen executable before the local variable goes out of scope.
    # shellcheck disable=SC2139
    alias cat="$bat_command --paging=never"
    if [ -z "${MANPAGER:-}" ] && "${find_executable[@]}" col >/dev/null 2>&1; then
      export MANPAGER="sh -c 'col -bx | $bat_command -l man -p'"
      export MANROFFOPT="${MANROFFOPT:--c}"
    fi
  fi

  if "${find_executable[@]}" duf >/dev/null 2>&1; then
    alias df='_helios_selene_disk_usage'
  fi
  if "${find_executable[@]}" grep >/dev/null 2>&1; then
    alias grep='grep --color=auto'
  fi
  if "${find_executable[@]}" ip >/dev/null 2>&1; then
    alias ip='ip -color=auto'
  fi
}

if [ "${1:-}" = --tools ]; then
  _helios_selene_init_tools
fi

if [ -z "${_helios_selene_prompt_loaded:-}" ]; then
  _helios_selene_init_prompt
  _helios_selene_prompt_loaded=1
fi
unset -f _helios_selene_init_prompt _helios_selene_init_tools
