#!/data/data/com.termux/files/usr/bin/bash
set -Eeuo pipefail

# Ctrl+C হ্যান্ডলার
trap 'echo -e "\n⏸️ ইনস্টলেশন থামানো হলো। আবার চালালে এখান থেকেই শুরু হবে।"; exit 130' INT

# ডান-মার্কার ফোল্ডার (যাতে আগের কাজ মনে রাখতে পারে)
STATE_DIR="$HOME/.smos_state"
mkdir -p "$STATE_DIR"

mark_done() { touch "$STATE_DIR/$1.done"; }
is_done() { [[ -f "$STATE_DIR/$1.done" ]]; }

echo -e "\033[1;34m🚀 SM OS ইনস্টলার শুরু হচ্ছে...\033[0m"

# --- ধাপ ১: বেস প্যাকেজ ---
if ! is_done "base_pkgs"; then
    echo -e "\033[1;33m📦 বেস প্যাকেজ চেক করা হচ্ছে...\033[0m"
    pkg update -y
    for pkg in x11-repo termux-x11-nightly firefox; do
        if ! pkg list-installed | grep -q "^$pkg/"; then
            echo "ইনস্টল করা হচ্ছে: $pkg"
            pkg install -y "$pkg"
        else
            echo "$pkg আগেই ইনস্টল করা আছে।"
        fi
    done
    mark_done "base_pkgs"
else
    echo -e "\033[1;32m✅ বেস প্যাকেজ আগেই সেটআপ করা আছে।\033[0m"
fi

# --- ধাপ ২: SM OS এর ফাইলগুলো সেটআপ ---
if ! is_done "smos_files"; then
    echo -e "\033[1;33m📂 SM OS ফাইল কপি হচ্ছে...\033[0m"
    mkdir -p "$HOME/.smos"
    cp -r desktop core store themes "$HOME/.smos/"
    mark_done "smos_files"
else
    echo -e "\033[1;32m✅ SM OS ফাইল আগেই সেটআপ করা আছে।\033[0m"
fi

# --- ধাপ ৩: শর্টকাট তৈরি ---
if ! is_done "shortcut"; then
    echo -e "\033[1;33m🔗 'smos' কমান্ড তৈরি হচ্ছে...\033[0m"
    cat > "$PREFIX/bin/smos" << 'EOF'
#!/data/data/com.termux/files/usr/bin/bash
# টার্মাক্স:X11 শুরু করে তার ভেতরে ফায়ারফক্সে SM OS ডেস্কটপ খোলে
termux-x11 :0 -xstartup "firefox $HOME/.smos/desktop/index.html" &
sleep 3
am start --user 0 -n com.termux.x11/.MainActivity
EOF
    chmod +x "$PREFIX/bin/smos"
    mark_done "shortcut"
fi

echo -e "\033[1;32m🎉 SM OS সফলভাবে ইনস্টল হয়েছে! চালাতে 'smos' টাইপ করুন।\033[0m"

