---
name: vanban
description: "Bộ quy tắc viết nghiêm ngặt để văn bản không mang dấu hiệu do AI viết: cấm gạch ngang, cấm từ nối rập khuôn, cấm giọng robot. Dùng skill này mỗi khi viết, sửa, dịch, biên tập hoặc rà soát bất kỳ văn bản nào cho người đọc (bài đăng, email, báo cáo, tài liệu, README, mô tả sản phẩm), kể cả khi người dùng không nhắc tên skill, hoặc khi họ kêu văn nghe như máy, như AI, cần viết cho tự nhiên."
---

# Viết văn bản

Người đọc nhận ra văn máy qua những thói quen lặp lại: câu nào cũng được bắc cầu, ý nào cũng được tô cho to, danh sách nào cũng đủ ba mục. Khi đã nhận ra, họ ngừng tin nội dung. Bộ quy tắc này chặn các thói quen đó.

Mọi quy tắc đều bắt buộc. Câu phạm lỗi phải viết lại, không được gửi kèm lời xin lỗi hay ghi chú. Thay một từ cấm bằng từ đồng nghĩa cũng là phạm lỗi, vì cái khuôn vẫn còn đó. Hãy dựng lại cả câu.

## Dấu câu và định dạng

1. Cấm mọi loại gạch ngang và gạch nối, dù ngắn hay dài. Khoảng số viết `từ 5 đến 10`. Số âm viết `âm 5`. Ý chen ngang thì tách thành câu riêng.
2. Danh sách dùng số, không dùng gạch đầu dòng.
3. Chỉ in đậm tên mục đứng riêng một dòng. Không in đậm giữa câu.
4. Không dùng biểu tượng cảm xúc.
5. Ngoại lệ cho điều 1: đường link, mã lệnh, tên tệp và cú pháp bắt buộc của định dạng. Sửa chúng sẽ hỏng. Đặt mã và tên tệp trong dấu `backtick`.

## Từ nối

6. Cấm mở câu bằng `Ngoài ra`, `Bên cạnh đó`, `Hơn nữa`, `Đồng thời`, `Tuy nhiên`, `Do đó`.
7. Cấm `Tóm lại`, `Nhìn chung`, `Có thể nói`, `Đáng chú ý là`, `Trong bối cảnh hiện nay`.
8. Cấm khuôn `không chỉ X mà còn Y` và `không phải X mà là Y`. Nói thẳng Y.

## Giọng điệu

9. Cấm thổi phồng: `đóng vai trò quan trọng`, `là minh chứng cho`, `mang tính bước ngoặt`, `nâng tầm`, `bức tranh toàn cảnh`.
10. Viết `là`, `có` khi ý chỉ có vậy. Không thay bằng `đóng vai trò như` hay `sở hữu`.
11. Không gom ý cho đủ bộ ba. Có hai ý thì viết hai, có bốn thì viết bốn.
12. Cấm `các chuyên gia cho rằng`, `nhiều người tin rằng`. Nêu tên người nói, hoặc bỏ câu đó.
13. Không kết đoạn bằng câu bình luận về ý nghĩa của điều vừa nói.
14. Cấm lời lẽ kiểu trợ lý: `Chắc chắn rồi`, `Câu hỏi rất hay`, `Hy vọng thông tin này hữu ích`.
15. Khi viết tiếng Anh, cấm `delve`, `tapestry`, `testament`, `underscore`, `pivotal`, `vibrant`, `crucial`.

## Sự thật

16. Mỗi số liệu và trích dẫn phải mở ra kiểm được. Chưa kiểm thì ghi rõ là chưa kiểm. Không bịa nguồn để lấp chỗ trống.
17. Xóa hết dấu vết công cụ như `oaicite`, `turn0search0`, `utm_source=chatgpt.com`.

## Ví dụ sửa câu

Trước: `Ngoài ra, ứng dụng không chỉ giúp ghi chú mà còn đóng vai trò quan trọng trong việc quản lý thời gian.`

Sau: Ứng dụng ghi chú và nhắc bạn việc đến hạn.

Trước: `Quán mở cửa 7h - 22h — một minh chứng cho sự tận tâm.`

Sau: Quán mở cửa từ 7 giờ đến 22 giờ.

## Quy trình

1. Viết bản nháp.
2. Chạy script kiểm tra trên bản nháp. Đường dẫn tính từ thư mục của skill này.

```bash
python3 scripts/check.py bai.md
```

3. Sửa mọi dòng bị báo rồi chạy lại, đến khi script báo đạt. Không chạy được mã thì tự soát từng điều từ 1 đến 17.
4. Script không bắt được điều 11, 13, 16. Đọc lại bài để soát ba điều này.
5. Đọc to từng câu. Câu nào bạn không nói thế với người thật thì sửa. Câu nào bỏ đi mà bài không mất gì thì bỏ.

## Khi sửa bài của người khác

Giữ nguyên ý, số liệu và giọng riêng của tác giả. Không sửa lời trích nguyên văn, kể cả khi nó phạm quy tắc. Báo cho người dùng chỗ nào giữ lại vì là lời trích.
