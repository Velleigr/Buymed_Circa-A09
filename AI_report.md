# Ghi chú về giả định, giới hạn và sử dụng AI

## 1. Cách sử dụng AI

Trong quá trình thực hiện, tôi sử dụng ChatGPT như một công cụ hỗ trợ học tập và phát triển phần mềm, cụ thể:

- Phân tích yêu cầu và đề xuất hướng triển khai theo từng bước.
- Rà soát mã nguồn, phát hiện lỗi logic và đề xuất cải thiện cấu trúc code.
- Hỗ trợ xây dựng dữ liệu kiểm thử, xác định kết quả kỳ vọng và hoàn thiện mã kiểm thử tự động.
- Phân tích thông báo lỗi và hỗ trợ khắc phục các vấn đề liên quan đến đường dẫn, import và thực thi chương trình.
- Hỗ trợ trình bày báo cáo kết quả và tài liệu hướng dẫn sử dụng.

Tôi chủ động xây dựng và chỉnh sửa mã nguồn dựa trên yêu cầu đề bài. AI được sử dụng để hỗ trợ giải thích, rà soát và hoàn thiện một số phần triển khai, đặc biệt là kiểm thử tự động, thay vì thay thế toàn bộ quá trình thực hiện.

## 2. Cách kiểm tra kết quả của solution
Các trường hợp kiểm thử được xây dựng dựa trên yêu cầu nghiệp vụ, bao gồm giá trị biên, dữ liệu không hợp lệ, điều kiện áp dụng ưu đãi, giới hạn giảm giá và miễn phí vận chuyển.

Kết quả thực tế được đối chiếu với kết quả kỳ vọng được xác định từ quy tắc nghiệp vụ. Các đề xuất từ AI được xem xét, điều chỉnh và kiểm tra thông qua việc thực thi chương trình, thay vì mặc định là chính xác.

Kết quả kiểm thử thực tế được lưu trong các tệp đầu ra tương ứng để phục vụ việc đối chiếu và đánh giá.

## 3. Cách kiểm tra kết quả của AI generated
Các nội dung và mã nguồn do AI đề xuất được tôi rà soát, đối chiếu với yêu cầu đề bài và kiểm tra thông qua việc thực thi chương trình. Tôi sử dụng dữ liệu mẫu, các trường hợp kiểm thử mở rộng, kiểm thử hồi quy để so sánh kết quả thực tế với kết quả kỳ vọng. Khi phát hiện sai lệch hoặc lỗi, tôi phân tích nguyên nhân, điều chỉnh mã nguồn và thực hiện kiểm thử lại. Các đề xuất của AI không được mặc định là chính xác mà chỉ được sử dụng sau khi đã xem xét và kiểm chứng.