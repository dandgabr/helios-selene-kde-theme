# Source this file from an interactive Bash or Zsh startup file.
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

if [ -z "${_helios_selene_prompt_loaded:-}" ]; then
  _helios_selene_init_prompt
  _helios_selene_prompt_loaded=1
fi
unset -f _helios_selene_init_prompt
