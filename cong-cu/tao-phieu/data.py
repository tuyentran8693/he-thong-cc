# Nguồn nội dung duy nhất cho bản online và bản in
def m(v): return f'{round(v*1000):,}'.replace(',','.')+'.000' if v>=.001 else ''
C=[ # ten, tuoi, mau, dich, mo ta, dau ra
('Kiddy','3,5–5 tuổi','k','A → B → C','Làm quen tiếng Anh qua nghe, nói và truyện tranh. Chủ đề gần gũi: màu sắc, gia đình, đồ chơi, con vật, đồ ăn, cảm xúc.','Nói được câu ngắn theo mẫu, hỏi đáp đơn giản như What’s this? It’s a dog','Pre-Starters'),
('Pre-Starters','5–7 tuổi','k','A (4,5–5 tuổi) → B (sắp hoặc đang học lớp 1) → C (lớp 1–2 chưa học tiếng Anh)','Học phonics từ âm đầu A–Z đến âm ghép. Mỗi cấp 6 chủ đề, mỗi chủ đề khoảng 10 từ và một mẫu câu hỏi đáp, có truyện tranh.','Có nền âm, từ vựng và bài nói ngắn để vào Starters','Starters'),
('Starters','7–9 tuổi','k','A → B → C','Học đủ nghe, nói, đọc, viết theo dạng bài Cambridge. Mỗi cấp 8 chủ đề, khoảng 85–106 từ cốt lõi. Mỗi buổi có 20 phút đọc.','Khung Pre A1 Starters. Nói 1–2 phút về chủ đề quen thuộc, trả lời có lý do','Movers'),
('Movers','8–10 tuổi','k','A → B → C','Ngữ pháp từ hiện tại đơn đến quá khứ, so sánh và tương lai. Chủ đề: sức khỏe, thiên nhiên, kỳ nghỉ, môi trường.','Khung A1 Movers. Viết đoạn văn ngắn, kể chuyện theo tranh, có thi thử Movers','Flyers'),
('Flyers','10–11 tuổi','t','A → B (cần bước đệm: Pre-Flyers)','Chủ đề rộng hơn: lễ hội, du lịch, phát minh, vũ trụ, lịch sử. Mỗi bài học có một project nói.','Khung A2 Flyers. Viết email, nhật ký, bưu thiếp; Flyers B thi thử và làm quen A2 Key','Jade'),
('Jade','11–14 tuổi','t','A → B → C (cần bước đệm: Pre-Jade A, B)','Chủ đề tuổi teen: trường học, công nghệ, phim ảnh, cộng đồng. Luyện đủ 4 kỹ năng theo dạng đề A2 Key.','Khung A2 Key (KET). Jade C thi thử KET đầy đủ và quay video Speaking','Sapphire'),
('Sapphire','11–15 tuổi','t','A → B → C','Ngữ pháp B1: các thì, bị động, điều kiện, tường thuật. Viết email, bài báo, truyện; làm vlog, phỏng vấn.','Khung B1 Preliminary (PET). Sapphire C làm quen IELTS Writing và thi IELTS mini','IELTS'),
]
CARE48='Mỗi cấp 48 buổi, khoảng 6 tháng (lớp kèm: 40 buổi, khoảng 5 tháng). 90 phút mỗi buổi.'
S=[
('Advanced','11–14 tuổi','t','48 buổi mỗi cấp, lớp tối đa 16 bạn','Chương trình nâng cao dành cho học viên thiếu niên. Cấp độ vào học xếp theo kết quả kiểm tra.'),
('4Cs · Thuyết trình','4–14 tuổi','s','20 buổi mỗi level, khoảng 5 tháng','Dùng tiếng Anh để tư duy, sáng tạo, hợp tác và trình bày. Mỗi khóa con làm 2 video dự án và 2 video kiểm tra để ba mẹ thấy tiến bộ.'),
('Debate · Tranh biện','Từ 9 tuổi','s','40 buổi mỗi cấp, khoảng 10 tháng · D0 → D4','Lập luận, phản biện và phân tích vấn đề. Phù hợp khi con đã có nền nghe nói khá; con chưa đủ nền thì học 4Cs trước.'),
('Grammar · Ngữ pháp','9–10, 13–14, 16–17 tuổi','s','48 buổi mỗi cấp, khoảng 6 tháng','Grammar 1 xây nền ngữ pháp tiểu học. Grammar 2 theo chương trình cấp 2 và ôn thi vào lớp 10. Grammar 3 theo chương trình cấp 3 và ôn thi tốt nghiệp.'),
('Active · Bổ trợ','Các khối lớp','s','Tính theo buổi, 90 phút','Bổ trợ thêm cho bạn đang theo lớp kỹ năng hoặc đã có nền cơ bản và biết tự học.'),
]
# IELTS: ten, so buoi, dau vao, dau ra, off, on
I1=[('Pronunciation','24 buổi · 3 tháng','Chưa có nền hoặc cần chỉnh âm','Phát âm, ngữ điệu; sẵn sàng vào lộ trình IELTS','2.800.000','2.500.000'),
('Foundation (3.5–4.5)','30 buổi · 3,5 tháng','A1+','Có nền tương đương 3.5–4.5, giao tiếp được theo chủ đề','3.000.000','2.700.000'),
('IELTS 4.0–5.0','30 buổi · 3,5 tháng','A2+ hoặc đầu B1','Tương đương 5.0+','3.000.000','2.700.000'),
('IELTS 5.5+','30 buổi · 3,5 tháng','B1+','Tương đương 5.5+','3.200.000','2.900.000'),
('IELTS 6.0+','30 buổi · 3,5 tháng','Đầu B2','Tương đương 6.0+','3.800.000','3.500.000'),
('Insight 6.5+','30 buổi · 3,5 tháng','B2','Tương đương 6.5–7.0','4.200.000','3.900.000')]
I2=[('Intensive 1','Mục tiêu 4.5+','7.400.000','6.660.000'),('Intensive 2','Mục tiêu 5.5+','7.400.000','6.660.000'),('Intensive 3','Mục tiêu 6.0+','8.900.000','8.010.000'),('Intensive 4','Mục tiêu 6.5+','8.900.000','8.010.000')]
I3=[('Test Prep','30 buổi · 2,5 tháng','5.500.000','5.500.000'),('Tutor Test Prep','20 buổi mỗi giai đoạn','7.500.000','6.750.000')]
FH=[('Kiddy, Pre-Starters','3.750.000'),('Starters','3.850.000'),('Movers','4.050.000'),('Pre-Flyers, Flyers','4.250.000'),('Pre-Jade, Jade','4.350.000'),('Sapphire','4.450.000'),('Grammar 1','4.000.000'),('Grammar 2','4.200.000'),('Grammar 3','4.400.000'),('Advanced','7.900.000')]
FS=[('4Cs level 1–2','20 buổi','2.600.000'),('4Cs level 3–4','20 buổi','2.800.000'),('4Cs level 5–6','20 buổi','3.000.000'),('4Cs level 7–8','20 buổi','3.200.000'),('4Cs level 9','20 buổi','3.400.000'),('Debate D0','40 buổi','7.000.000'),('Debate D1–D4','40 buổi','8.000.000'),('Advanced Grammar','24 buổi','4.000.000'),('Active','1 buổi','130.000')]
D1=[('Kiddy, Pre-Starters','4.300.000'),('Starters','4.600.000'),('Movers','4.800.000'),('Pre-Flyers, Flyers','5.500.000'),('Pre-Jade, Jade','5.600.000'),('Sapphire','5.800.000')]
D2=[('4Cs level 1–2','20 buổi','3.200.000'),('4Cs level 3–4','20 buổi','3.500.000'),('4Cs level 5–6','20 buổi','3.700.000'),('4Cs level 7–8','20 buổi','4.000.000'),('4Cs level 9–10','20 buổi','4.300.000'),('4Cs level 11–12','20 buổi','4.600.000'),('4Cs level 13–14','20 buổi','4.900.000'),('4Cs level 15–16','20 buổi','5.200.000')]
UD=[('5%','Anh, chị, em ruột cùng học','Mỗi bạn giảm 5%. Cần ảnh rõ hoặc bản sao giấy khai sinh, không cần công chứng.'),
('5%','Học cùng lúc từ 3 lớp','Áp dụng cho học viên học song song từ 3 lớp trở lên.'),
('10%','Học thêm 4Cs','Bạn đang học lớp 4 kỹ năng, giảm trên học phí khóa 4Cs đầu tiên.'),
('5–10%','Lớp kèm, Advanced lâu năm','Học liên tục trên 1 năm giảm 5%, trên 3 năm giảm 10%.'),
('5%','Học 2 lớp có Debate hoặc Advanced Grammar','Chỉ giảm trên học phí lớp Debate hoặc Advanced Grammar.'),
('5%','Học cùng lúc 2 lớp IELTS','Giảm 5% học phí.')]
QA=[('Con có được học thử không?','Có, mỗi bạn được học thử 1 buổi. Con hợp lớp và học tiếp thì buổi đó tính là buổi đầu của khóa, có tính phí. Con chưa hợp và chuyển sang lớp khác thì buổi học thử không tính phí. Khi cần xem thêm, Trung tâm sắp xếp buổi học thử thứ 2.'),
('Con đã học ở trường hoặc nơi khác, có phải học lại từ đầu?','Không. Con làm bài kiểm tra đầu vào, sau đó được xếp vào cấp độ phù hợp. Tuổi trong lộ trình chỉ để tham khảo.'),
('Chọn lớp truyền thống hay lớp kèm?','Lớp truyền thống hợp với bạn theo được nhịp chung và học phí nhẹ hơn. Lớp kèm hợp khi con cần tăng tốc, cần lấy lại nền hoặc khó sắp lịch theo lớp nhóm.'),
('Con nhút nhát, ít nói có theo kịp không?','Ở lứa nhỏ, con luyện nói qua thơ, truyện và Show & Tell nên mạnh dạn dần. Ba mẹ hãy cho tư vấn viên biết tính cách của con để giáo viên lưu ý từ buổi đầu.'),
('Con học cấp 2, nên vào IELTS luôn không?','Nếu con cần thi trong 1,5–2 năm tới, con có thể vào lộ trình IELTS. Nếu chưa cần gấp, con nên xây nền KET và PET trước rồi chuyển sang IELTS.'),
('Trung tâm có cam kết band IELTS không?','MTEC không cam kết điểm thi thật. Đầu ra của khóa là mức năng lực tương đương, đạt được khi con đi học đều, tương tác trên lớp, làm đủ bài và không gián đoạn quá 1 tháng.'),
('Ba mẹ không biết tiếng Anh thì kèm con thế nào?','Ba mẹ chỉ cần mở bài nghe cho con mỗi ngày và nhắc con làm bài giáo viên gửi trong nhóm Zalo của lớp.')]
AD=[('Cơ sở 1','02 Kiệt 18 Lê Đức Anh, P. Vỹ Dạ'),('Cơ sở 2','06 Nguyễn Viết Song, P. Vỹ Dạ'),('Cơ sở 3','LKV 11-19 Royal Park, TDP Xuân Hòa, P. Vỹ Dạ'),('Cơ sở 4','CM1-02 Eco Garden, TDP Xuân Hòa, P. Vỹ Dạ'),('Cơ sở 5','CM2-27 Eco Garden, TDP Xuân Hòa, P. Vỹ Dạ')]
PH=[('Hotline Huế','0777 517 789'),('Hotline Đà Nẵng','0799 455 789'),('Tiền tiểu học','093 241 0789'),('Starters','093 471 0789'),('Movers','0766 647 789'),('Thiếu niên','0905 399 560'),('IELTS','077 997 3365'),('Kế toán','0934 930 789')]
# lo trinh: ten, phu, tu, den, mau, chu
R=[('Kiddy','Làm quen',3.5,5,'k','3,5–5'),('Pre-Starters','Nền âm, từ vựng',5,7,'k','5–7'),('Starters','Pre A1',7,9,'k','7–9'),('Movers','A1',8,10,'k','8–10'),('Flyers','A2',10,11.6,'t','10–11'),('Jade','A2 Key (KET)',11,14,'t','11–14'),('Sapphire','B1 (PET)',11,15,'t','11–15'),('Advanced','Nâng cao',11,14,'t','11–14'),('IELTS','Học thuật',12,18,'i','Từ 12'),('4Cs','Thuyết trình',4,14,'s','4–14'),('Debate','Tranh biện',9,18,'s','Từ 9'),('Grammar','Ngữ pháp',9,10.8,'s','9–10')]

F6=[('Kiddy, Pre-Starters','7.700.000'),('Starters','8.200.000'),('Movers','8.800.000'),('Flyers','8.900.000'),('Jade','9.200.000'),('Sapphire','9.600.000')]
