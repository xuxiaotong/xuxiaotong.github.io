#!/bin/sh
# The optional offline gems are local to this Mac and never published.
set -eu
cd "$(dirname "$0")"
if [ -x vendor/gems/bin/jekyll ]; then
  export GEM_HOME="$PWD/vendor/gems"
  export GEM_PATH="$GEM_HOME"
  export JEKYLL_NO_BUNDLER_REQUIRE=true
  set -- "$GEM_HOME/bin/jekyll"
else
  set -- bundle exec jekyll
fi
exec "$@" serve --safe --watch --force_polling --host 127.0.0.1 --port "${PORT:-4000}"
