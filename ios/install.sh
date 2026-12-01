#!/usr/bin/env dash
# TubeLoad for iPhone - installer for the free a-Shell app.
#
# In a-Shell type (one line):
#   curl -fsSL https://raw.githubusercontent.com/giga2001/TubeLoad/main/ios/install.sh -o install.sh && sh install.sh
#
# Running it again updates everything.
set -eu
RAW=https://raw.githubusercontent.com/giga2001/TubeLoad/main/ios
DOCS="$HOME/Documents"
APP="$DOCS/TubeLoad/app"
mkdir -p "$APP" "$DOCS/bin" "$DOCS/TubeLoad/Video" "$DOCS/TubeLoad/Music"

echo "1/4  YouTube helper (yt-dlp-ios, uses a-Shell's built-in JavaScript)..."
cd "$DOCS"
if [ -d yt-dlp-ios.git ]; then
	(cd yt-dlp-ios.git && lg2 pull) || echo "     (could not update it, keeping the installed copy)"
else
	lg2 clone https://github.com/yousif-toama/yt-dlp-ios.git
fi

echo "2/4  yt-dlp..."
pip install --user --upgrade --disable-pip-version-check "yt-dlp[curl-cffi]" yt-dlp-ejs

echo "3/4  TubeLoad..."
curl -fsSL "$RAW/tubeload.py" -o "$APP/tubeload.py"
curl -fsSL "$RAW/tubeload.sh" -o "$APP/tubeload.sh"
cp "$APP/tubeload.sh" "$DOCS/bin/tubeload"
chmod +x "$APP/tubeload.sh" "$DOCS/bin/tubeload" || true
date +%Y%m%d >"$APP/.updated"

echo "4/4  Done!"
echo ""
echo "Copy a video link, then type:   tubeload"
echo "(if that is not found:          sh ~/Documents/TubeLoad/app/tubeload.sh)"
echo "Georgian / ქართული:            tubeload --lang ka"
