import base64,re,segno
from data import *
b64=lambda p,m:f'data:image/{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
IMG={k:b64('tai-nguyen/'+k+'.png','png') for k in ['logo_w','logo_c']}
URL=open('tai-nguyen/url.txt').read().strip()
def ic(n):
    s=open(f'node_modules/lucide-static/icons/{n}.svg').read(); s=s[s.index('<svg'):]
    return '<svg class=ic aria-hidden=true viewBox="0 0 24 24" fill=none stroke=currentColor stroke-width=2 stroke-linecap=round stroke-linejoin=round>'+s[s.index('>')+1:]
ICON={'Kiddy':'blocks','Pre-Starters':'a-large-small','Starters':'message-circle','Movers':'bike','Flyers':'plane','Jade':'gem','Sapphire':'sparkles','Advanced':'rocket','4Cs · Thuyết trình':'presentation','Debate · Tranh biện':'messages-square','Grammar · Ngữ pháp':'pencil-ruler','Active · Bổ trợ':'zap','IELTS':'graduation-cap'}
# canh hoa theo logo
def petals(cls=''):
    p='M0 0C38 -52 118 -84 190 -78C172 -8 96 34 0 0Z'
    return f'<svg class="pet {cls}" aria-hidden=true viewBox="-6 -190 210 380"><g transform="rotate(-38)"><path fill="#F7B51D" d="M4 -10C46 -62 126 -62 184 -10C126 30 46 30 4 -10Z"/></g><path fill="#F0562B" d="M10 0C54 -46 132 -46 186 0C132 46 54 46 10 0Z"/><g transform="rotate(38)"><path fill="#B565C4" d="M4 10C46 -30 126 -30 184 10C126 62 46 62 4 10Z"/></g></svg>'
def qr():
    segno.make(URL,error='m').save('n/qr.svg',scale=5,border=4,dark='#000',svgclass=None,omitsize=True); q=open('n/qr.svg').read(); return q[q.index('<svg'):]
# chang duong: ten, tuoi, mau, moc, con lam duoc gi
ROAD=[('Kiddy','3,5–5','k','Làm quen','Nói câu ngắn theo mẫu, hỏi đáp đơn giản'),
('Pre-Starters','5–7','k','Nền âm','Đọc được âm A–Z và âm ghép, có vốn từ đầu tiên'),
('Starters','7–9','k','Pre A1','Nói 1–2 phút về chủ đề quen thuộc'),
('Movers','8–10','k','A1','Viết đoạn văn ngắn, kể chuyện theo tranh'),
('Flyers','10–11','t','A2','Viết email, nhật ký, làm project nói'),
('Jade','11–14','t','A2 Key (KET)','Đủ 4 kỹ năng theo dạng đề KET'),
('Sapphire','11–15','t','B1 (PET)','Viết bài báo, làm vlog, phỏng vấn'),
('IELTS','Từ 12','i','3.5 đến 6.5+','Bắt đầu từ Foundation, đi tới band mục tiêu')]
EG=[('4','Kiddy','4Cs','k'),('7','Pre-Starters hoặc Starters','4Cs','k'),('10','Movers hoặc Flyers','4Cs, Debate, Grammar 1','t'),('13','Jade, Sapphire, Advanced hoặc IELTS','4Cs, Debate, Grammar 2','t')]
STEP=[('phone','Hẹn lịch','Gọi hoặc nhắn Zalo tên, tuổi, lớp và giờ rảnh của con.'),('clipboard-check','Kiểm tra đầu vào','Giáo viên đánh giá trình độ. IELTS có bài Đọc và Nghe online.'),('route','Nhận tư vấn','Xem kết quả, chọn khóa, mô hình lớp và lịch học.'),('hand','Học thử 1 buổi','Giáo viên nhận xét mức độ phù hợp với lớp.'),('file-check','Nhận phiếu thông báo','Có lớp, lịch, cơ sở, học phí và hạn đóng.')]
ST=[('Pronunciation','Chưa có nền','Phát âm chuẩn hơn','24 buổi'),('Foundation','A1+','3.5–4.5','30 buổi'),('IELTS 4.0–5.0','A2+ / B1','5.0+','30 buổi'),('IELTS 5.5+','B1+','5.5+','30 buổi'),('IELTS 6.0+','Đầu B2','6.0+','30 buổi'),('Insight 6.5+','B2','6.5–7.0','30 buổi')]
POL=[('calendar-off','Con vắng nhiều buổi liên tục','<b>Lớp truyền thống:</b> từ 5 buổi giảm 50%, từ 9 buổi giảm 70% học phí các buổi đã nghỉ. <b>Lớp kèm và 4Cs:</b> từ 3 buổi giảm 50%. Cần báo trước; phần giảm trừ vào khóa sau.'),
('pause','Con phải tạm dừng','Chuyển nhượng 100% học phí còn lại cho học viên khác đang học, hoặc bảo lưu 100% trong 2 năm. Không cần mức tối thiểu.'),
('gift','Đóng trọn khóa trong 1 tuần','Con được tặng quà đầu khóa: balo, áo mưa, dù, mũ bảo hiểm hoặc bình giữ nhiệt, tùy thời điểm.'),
('repeat','Thi lại IELTS','Có ngày thi lại trong 1 tháng: miễn phí các buổi Test Prep đến ngày thi. Trong 3 tháng: giảm 50% học phí Test Prep.')]
X=lambda a:(a-3)/15*100
def bar(a,b,c,t): return f'<b class="bar {c}" style="left:{X(a):.2f}%;width:{X(b)-X(a):.2f}%"><span>{t}</span></b>'
def chart():
    o='<div class=chart><div class="cr ax"><span>Tuổi</span><div>'+''.join(f'<i style="left:{X(a+.5):.2f}%">{a}</i>' for a in range(3,18))+'</div></div>'
    for n,s,a,b,c,t in R:
        x=bar(a,b,c,t)+(bar(13,14.8,'s','13–14')+bar(16,17.8,'s','16–17') if n=='Grammar' else '')
        o+=f'<div class="cr{" gap" if n=="4Cs" else ""}"><span><b>{n}</b><small>{s}</small></span><div>{x}</div></div>'
    return o+'</div>'
def course(n,t,c,d,o,k): return f'<article class="co {c}"><i class=pt>{ic(ICON[n])}</i><h3>{n}</h3><span class=age>{t}</span><p>{d}</p>'+(f'<p class=out><b>Sau khóa</b>{o}.</p>' if o else '')+f'<p class=lv>{k}</p></article>'
KC={n:course(n,t,c,d,o,'Cấp '+k+' · Học tiếp '+nx) for n,t,c,k,d,o,nx in C}
SC={n:course(n,t,c,d,'',k) for n,t,c,k,d in S}
def fee(rows,c='',h=''): return f'<table class="fee {c}">'+(f'<caption>{h}</caption>' if h else '')+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for r in rows)+'</table>'
