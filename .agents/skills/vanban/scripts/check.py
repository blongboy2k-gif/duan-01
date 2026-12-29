#!/usr/bin/env python3
"""Soát văn bản theo bộ quy tắc trong SKILL.md.

Cách dùng: python3 check.py tep.md (hoặc dấu gạch nối để đọc từ stdin).
Mã thoát: 0 là đạt, 1 là có lỗi, 2 là gọi sai hoặc không đọc được tệp.
"""
import re
import sys
import unicodedata


def nfc(text):
    return unicodedata.normalize("NFC", text)


DASHES = re.compile("[\\-\u2010-\u2015\u2212\ufe58\ufe63\uff0d]")
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")
OPENINGS = ["ngoài ra", "bên cạnh đó", "hơn nữa", "đồng thời", "tuy nhiên", "do đó"]
PHRASES = [
    (7, ["tóm lại", "nhìn chung", "có thể nói", "đáng chú ý là", "trong bối cảnh hiện nay"]),
    (9, ["đóng vai trò quan trọng", "là minh chứng cho", "một minh chứng cho",
         "mang tính bước ngoặt", "nâng tầm", "bức tranh toàn cảnh"]),
    (10, ["đóng vai trò như"]),
    (12, ["các chuyên gia cho rằng", "nhiều người tin rằng"]),
    (14, ["chắc chắn rồi", "câu hỏi rất hay", "hy vọng thông tin này hữu ích"]),
    (15, ["delve", "tapestry", "testament", "underscore", "pivotal", "vibrant", "crucial"]),
]
FRAMES = re.compile(nfc(r"\bkhông chỉ\b[^.!?]*\bmà còn\b|\bkhông phải\b[^.!?]*\bmà là\b"), re.I)
TRACES = re.compile(r"oaicite|turn\d+(?:search|view|news)\d+|utm_source=(?:chatgpt|openai)", re.I)


def word(phrase):
    return re.compile(r"(?<!\w)" + re.escape(nfc(phrase)) + r"(?!\w)", re.I)


def is_frontmatter(block):
    """Chỉ coi là frontmatter khi giống YAML, để đường kẻ đầu bài không che lỗi."""
    key = r"[A-Za-z_][A-Za-z0-9_\-]*:(\s.*)?"
    if not block or not re.fullmatch(key, block[0]):
        return False
    # Sau khóa đầu tiên: khóa khác, dòng thụt lề, mục danh sách, chú thích, dòng trống.
    return all(re.fullmatch(key + r"|\s+.*|-\s.*|#.*|", line) for line in block)


def visible_lines(text):
    """Bỏ frontmatter, khối mã và mã trong dòng.

    Trả về (các cặp số dòng và nội dung, số dòng mở khối mã chưa đóng hoặc None).
    Khối mã chưa đóng vẫn được soát, để không che mất lỗi.
    """
    lines = text.splitlines()
    start = 0
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                if is_frontmatter(lines[1:i]):
                    start = i + 1
                break
    visible, held = [], []
    fence, opened = None, None
    for number, line in enumerate(lines[start:], start + 1):
        clean = (number, re.sub(r"`[^`]*`", " ", line))
        if fence:
            # Dòng đóng chỉ gồm dấu rào, không kèm chữ nào.
            closing = re.fullmatch(r"\s*(`{3,}|~{3,})\s*", line)
            if closing and closing.group(1).startswith(fence):
                fence, held = None, []
            else:
                held.append(clean)
            continue
        # Sau dấu rào bằng backtick không được có backtick nào khác.
        mark = re.match(r"\s*(`{3,}(?=[^`]*$)|~{3,})", line)
        if mark:
            fence, opened = mark.group(1), number
            held = [clean]
            continue
        visible.append(clean)
    if fence:
        return visible + held, opened
    return visible, None


def check(text):
    errors = []
    lines, unclosed = visible_lines(nfc(text))
    if unclosed:
        errors.append((unclosed, 5, "khối mã mở mà không đóng"))
    for number, line in lines:
        def report(rule, what):
            errors.append((number, rule, what))

        for found in TRACES.findall(line):
            report(17, "dấu vết công cụ: " + found)
        prose = re.sub(r"https?://[^\s)>\]]+", " ", line)
        table_rule = "|" in prose and re.fullmatch(r"[\s|:\-]+", prose)
        if not table_rule and DASHES.search(prose):
            report(1, "gạch ngang hoặc gạch nối")
        if EMOJI.search(prose):
            report(4, "biểu tượng cảm xúc")
        if "**" in prose and not re.fullmatch(r"\s*(#+\s*)?\*\*[^*]+\*\*:?\s*", prose):
            report(3, "in đậm giữa câu")
        for sentence in re.split(r"(?<=[.!?…:])\s+", prose):
            head = re.sub(r"^(?:\s|[#>*+\-|\"'“‘(]|\d+[.)])+", "", sentence)
            for opening in OPENINGS:
                if word(opening).match(head):
                    report(6, "mở câu bằng: " + opening)
        for rule, phrases in PHRASES:
            for phrase in phrases:
                if word(phrase).search(prose):
                    report(rule, "cụm cấm: " + phrase)
        if FRAMES.search(prose):
            report(8, "khuôn câu phủ định song song")
    return errors


def main():
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        if sys.argv[1] == "-":
            text = sys.stdin.read()
        else:
            with open(sys.argv[1], encoding="utf-8-sig") as handle:
                text = handle.read()
    except (OSError, UnicodeError) as error:
        print("Không đọc được tệp:", error, file=sys.stderr)
        return 2
    errors = check(text)
    for number, rule, what in errors:
        print(f"Dòng {number}, điều {rule}: {what}")
    print(f"Có {len(errors)} lỗi." if errors else "Đạt các điều kiểm được bằng máy.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
