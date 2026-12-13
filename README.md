# tool-edit-skills

Nơi phát hành cho app **Tool Edit**: app tự đọc `manifest.json` ở đây (khi có mạng, tối đa 1 lần/ngày) để tải:

- **Gói skills** mới (`skills-<phiên bản>.zip`): hiệu ứng, chuyển động chữ, mẫu chữ, phong cách, công thức, SFX.
- **Bản app** mới (`app-<phiên bản>.zip`): app luôn hỏi người dùng trước khi cài, có sao lưu và tự quay lại nếu lỗi.

`manifest.json.sig` là chữ ký Ed25519 của `manifest.json`; manifest ghi mã sha256 của từng file zip.
App bỏ qua mọi gói có chữ ký hoặc sha256 không khớp. Mã nguồn từng gói skills nằm trong `nguon/<phiên bản>/`.

Không sửa tay các file ở thư mục gốc: chúng được tạo và ký bằng `tools/make_skills_pack.py` của app.
