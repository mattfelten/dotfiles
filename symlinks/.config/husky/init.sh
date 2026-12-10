# Sourced by husky before every git hook. Hooks don't get the interactive shell's nvm setup,
# so put an nvm-installed Node that has pnpm on PATH (pnpm is installed per Node version).
for dir in "$HOME"/.nvm/versions/node/*/bin; do
  [ -x "$dir/pnpm" ] && PATH="$dir:$PATH"
done
export PATH
