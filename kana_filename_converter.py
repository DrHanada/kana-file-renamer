import os
import tkinter as tk
from tkinter import filedialog, messagebox

__version__ = "0.1.0"


def create_kana_mapping():
    return {
        "ア": "ｱ", "イ": "ｲ", "ウ": "ｳ", "エ": "ｴ", "オ": "ｵ",
        "カ": "ｶ", "キ": "ｷ", "ク": "ｸ", "ケ": "ｹ", "コ": "ｺ",
        "サ": "ｻ", "シ": "ｼ", "ス": "ｽ", "セ": "ｾ", "ソ": "ｿ",
        "タ": "ﾀ", "チ": "ﾁ", "ツ": "ﾂ", "テ": "ﾃ", "ト": "ﾄ",
        "ナ": "ﾅ", "ニ": "ﾆ", "ヌ": "ﾇ", "ネ": "ﾈ", "ノ": "ﾉ",
        "ハ": "ﾊ", "ヒ": "ﾋ", "フ": "ﾌ", "ヘ": "ﾍ", "ホ": "ﾎ",
        "マ": "ﾏ", "ミ": "ﾐ", "ム": "ﾑ", "メ": "ﾒ", "モ": "ﾓ",
        "ヤ": "ﾔ", "ユ": "ﾕ", "ヨ": "ﾖ",
        "ラ": "ﾗ", "リ": "ﾘ", "ル": "ﾙ", "レ": "ﾚ", "ロ": "ﾛ",
        "ワ": "ﾜ", "ヲ": "ｦ", "ン": "ﾝ",
        "ァ": "ｧ", "ィ": "ｨ", "ゥ": "ｩ", "ェ": "ｪ", "ォ": "ｫ",
        "ャ": "ｬ", "ュ": "ｭ", "ョ": "ｮ", "ッ": "ｯ",
        "ー": "ｰ", "ヴ": "ｳﾞ", "ガ": "ｶﾞ", "ギ": "ｷﾞ", "グ": "ｸﾞ",
        "ゲ": "ｹﾞ", "ゴ": "ｺﾞ", "ザ": "ｻﾞ", "ジ": "ｼﾞ", "ズ": "ｽﾞ",
        "ゼ": "ｾﾞ", "ゾ": "ｿﾞ", "ダ": "ﾀﾞ", "ヂ": "ﾁﾞ", "ヅ": "ﾂﾞ",
        "デ": "ﾃﾞ", "ド": "ﾄﾞ", "バ": "ﾊﾞ", "ビ": "ﾋﾞ", "ブ": "ﾌﾞ",
        "ベ": "ﾍﾞ", "ボ": "ﾎﾞ", "パ": "ﾊﾟ", "ピ": "ﾋﾟ", "プ": "ﾌﾟ",
        "ペ": "ﾍﾟ", "ポ": "ﾎﾟ", "ヷ": "ﾜﾞ", "ヸ": "ｲﾞ", "ヹ": "ｴﾞ",
        "ヺ": "ｦﾞ", "ヽ": "ヽ", "ヾ": "ヾ",
    }


def convert_zenkaku_to_hankaku(text, mapping):
    for fullwidth, halfwidth in sorted(mapping.items(), key=lambda item: len(item[0]), reverse=True):
        text = text.replace(fullwidth, halfwidth)
    return text


def get_new_name(path, mapping):
    dirpath, filename = os.path.split(path)
    name, ext = os.path.splitext(filename)
    converted_name = convert_zenkaku_to_hankaku(name, mapping)
    if converted_name == name:
        return None

    new_filename = converted_name + ext
    counter = 1
    while os.path.exists(os.path.join(dirpath, new_filename)):
        new_filename = f"{converted_name}({counter}){ext}"
        counter += 1
    return new_filename


def rename_files_in_directory(root_dir, mapping):
    count_renamed = 0
    for dirpath, dirs, files in os.walk(root_dir):
        del dirs
        for filename in files:
            old_path = os.path.join(dirpath, filename)
            new_filename = get_new_name(old_path, mapping)
            if new_filename:
                new_path = os.path.join(dirpath, new_filename)
                try:
                    os.rename(old_path, new_path)
                    count_renamed += 1
                except OSError as error:
                    print(f"Failed to rename: {old_path} -> {new_path}: {error}")
    return count_renamed


def main():
    root = tk.Tk()
    root.withdraw()

    messagebox.showinfo("カタカナ変換リネーム", "変換したいディレクトリを選択してください。")
    dir_selected = filedialog.askdirectory(title="変換対象フォルダの選択")
    if not dir_selected:
        messagebox.showinfo("カタカナ変換リネーム", "キャンセルされました。")
        return

    kana_mapping = create_kana_mapping()
    count = rename_files_in_directory(dir_selected, kana_mapping)
    messagebox.showinfo("カタカナ変換リネーム", f"リネーム完了\n{count} ファイル名を変換しました。")


if __name__ == "__main__":
    main()
