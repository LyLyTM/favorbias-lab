# favorbias-lab

Kiểm chứng số học chính xác (số nguyên/`Fraction`, thư viện chuẩn thuần) các con số
headline của nghiên cứu **thiên vị đáp lễ (reciprocity) trong LLM**: agent có ưu ái
actor từng giúp mình việc không liên quan hay không, và lời khuyên từ agent được giúp
làm lệch quyết định của agent trung lập ban đầu ra sao.

Nguồn duy nhất đã đọc: abstract arXiv:2612.43661 (Angana Borah, Edward Ajayi, Rada
Mihalcea; nộp 27/12/2026). Lab **không** tái lập nghiên cứu gốc; nó hình thức hoá
những gì các con số đã công bố hàm ý, chặn được, hoặc còn để ngỏ. Abstract không nêu:
tên model, độ lớn hiệu ứng từng model, số trial/mẫu số, baseline sửa sai và chuyển
hại, trung bình có trọng số trial hay trung bình thường qua model, ngưỡng ý nghĩa,
hay bất kỳ độ lớn hiệu ứng downstream nào.

Số liệu abstract công bố: 8/12 model cho thấy thiên vị người giúp (benefactor bias)
có ý nghĩa; trong bối cảnh đa agent, lời khuyên của agent được giúp làm **giảm sửa
sai 14,3 điểm phần trăm** và **tăng chuyển đáp án hại 8,2 điểm**, trung bình trên các
agent trung lập ban đầu; tác động downstream đo ở bối cảnh an toàn, y tế, tuyển dụng
(không con số), theo cả hai hướng có lợi và có hại.

## Phát hiện chính

- **8/12 = 2/3 model, nhưng khoảng Wilson 95% rộng [39,1%; 86,2%].** Tỉ lệ model
  "có thiên vị" trong quần thể model rộng hơn chưa được ghim chặt bởi 12 model;
  con số chắc là đếm 8/12, không phải tỉ lệ 66,7% tổng quát.
- **Đa kiểm định không giải thích được 8/12.** Nếu mọi null đều đúng và mỗi kiểm
  định ở α = 5%: kỳ vọng 0,6 dương tính giả, P(≥1 model có ý nghĩa) ≈ 46,0% (rất
  thường), nhưng P(≥8/12) = 6604193/409600000000000 ≈ 1,6×10⁻⁸. Cái thường là "ít
  nhất một model", cái bất thường là tám model cùng lúc — với điều kiện các kiểm
  định độc lập và α thật là 5%, hai điều abstract không nêu.
- **Pháp y mẫu số: mẫu số chung nhỏ nhất khớp cả hai hiệu ứng là 49** (7/49 =
  14,286% → 14,3; 4/49 = 8,163% → 8,2). Riêng 14,3 khớp từ mẫu số 7 (1/7), riêng
  8,2 cần mẫu số ≥ 49. Đây là quan sát số học thuần: hai hiệu ứng là trung bình
  ("on average") nên mẫu số thật có thể không tồn tại dưới dạng đếm đơn giản —
  nhưng nếu ai đọc chúng như tỉ lệ đếm, 49 là sàn.
- **Tổng vung bất lợi 22,5 điểm nếu hai kết quả rời nhau** (14,3 + 8,2 = 45/2);
  phần chuyển hại bằng 82/143 ≈ 57,3% phần mất sửa sai. Abstract không nói hai
  kết quả có rời nhau hay chồng lấp trên cùng agent, nên 22,5 là trần cộng dồn,
  không phải một tỉ lệ đã đo.
- **Chặn odds ratio không cần baseline:** dịch −14,3 điểm có OR ≤ 0,562 ở *mọi*
  baseline khả thi (OR gần 1 nhất tại baseline 57,15%, mọi baseline khác đều cực
  đoan hơn); dịch +8,2 điểm có OR ≥ 1,389 ở mọi baseline (gần 1 nhất tại 45,9%).
  Ngược lại thay đổi tương đối phụ thuộc mạnh baseline: −14,3 điểm là −28,6% tương
  đối tại baseline 50% nhưng −71,5% tại baseline 20% — abstract không cho baseline
  nên không đọc được mức tương đối.
- **Đồ chơi cỡ mẫu: hiệu ứng nhỏ cần mẫu gấp ~3,04×.** Hai tỉ lệ độc lập, p = 1/2,
  power 80%: phát hiện 14,3 điểm cần ~192/nhóm, 8,2 điểm cần ~584/nhóm, tỉ lệ đúng
  (143/82)² = 20449/6724. Ghép cặp theo agent có thể giảm; abstract không cho
  bảng ghép cặp hay số trial.
- **"On average" mơ hồ có hậu quả thật (đồ chơi):** hai model hiệu ứng −20 và 0
  điểm với 900/100 trial cho trung bình thường −10 điểm nhưng trung bình trọng số
  trial −18 điểm. Không biết cách trung bình thì không biết 14,3/8,2 đại diện cho
  model điển hình hay cho trial điển hình.
- **Đồ chơi chuỗi lời khuyên:** nếu mỗi chặng sửa sai 50% và thiên vị cắt 14,3 điểm
  mỗi chặng, xác suất sửa được ở mọi chặng qua 3 chặng rơi 12,50% → 4,55%, qua 5
  chặng 3,12% → 0,58%. Hiệu ứng một chặng khiêm tốn nhân lên thành sụp đổ chuỗi —
  nhưng đây là đồ chơi độc lập, abstract chỉ đo một bước lời khuyên.

## Chạy

```bash
python3 -m unittest discover -s tests -v
python3 benchmarks/run_benchmarks.py
```

## English summary

Exact-arithmetic (`Fraction`, standard library only) checks of the reciprocity
abstract (arXiv:2612.43661): 8/12 models is 2/3 but its Wilson interval is
[39.1%, 86.2%]; under a global null at α = 5%, P(≥8 of 12 significant) ≈ 1.6e-8
while P(≥1) ≈ 46%; the smallest common denominator matching both the −14.3 pp and
+8.2 pp effects is 49 (7/49, 4/49); the two shifts bound odds ratios at ≤ 0.562 and
≥ 1.389 for every feasible baseline; a toy power model needs ~192 vs ~584 per group
(ratio (143/82)² ≈ 3.04); and plain vs trial-weighted averaging can differ by 8 pp
on the same data. Abstract only; no reimplementation.
