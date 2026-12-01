#!/usr/bin/env dash
# TubeLoad for iPhone - start script for a-Shell.
# Once a day it updates yt-dlp and TubeLoad itself, then starts TubeLoad.
RAW=https://raw.githubusercontent.com/giga2001/TubeLoad/main/ios
APP="$HOME/Documents/TubeLoad/app"
TODAY=$(date +%Y%m%d)

if [ "$(cat "$APP/.updated" 2>/dev/null)" != "$TODAY" ]; then
	echo "Checking for updates..."
	# yt-dlp-ejs: YouTube's JavaScript challenge scripts. (yt-dlp[default] would pull in a C
	# extension that a-Shell cannot install.)
	pip install --user --upgrade --disable-pip-version-check "yt-dlp[curl-cffi]" yt-dlp-ejs >/dev/null 2>&1 ||
		echo "Could not update yt-dlp, using the installed version."
	if curl -fsSL "$RAW/tubeload.py" -o "$APP/tubeload.py.new"; then
		mv "$APP/tubeload.py.new" "$APP/tubeload.py"
	fi
	echo "$TODAY" >"$APP/.updated"
fi

python "$APP/tubeload.py" "$@"
