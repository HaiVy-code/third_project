from guizero import App, Box, Text, Picture
cuaso = App(title = "bai_bao_hom_nay", width = 800, height = 500)
box1 = Box(cuaso, align = "left")
box2 = Box(cuaso, align = "top")
chu = Text(box2, text = 
"Những tin nhắn của cán bộ thủy văn ở vùng \n"
"lũ Lạng Sơn khiến ai cũng xúc động \n"
" \n"
"HHTO - Giữa tình hình ngập lụt ở Lạng Sơn,\n"
"những tin nhắn ít ỏi của một cán bộ \n"
"ở trạm thủy văn trước khi điện thoại \n"
"hết pin khiến ai đọc cũng xúc động \n"
"càng cảm phục, biết ơn những con \n"
"người can đảm ấy.Sự cố vỡ một phần \n"
"thân đập ở nhà máy Thủy điện Bắc Khê \n"
"1 (xã Tân Tiến, tỉnh Lạng Sơn) vào trưa \n"
"7/10 cùng việc nước dâng cao từ hệ thống \n"
"sông suối khiến nhiều nơi ở tỉnh Lạng Sơn \n"
"việc nước dâng cao từ hệ thống sông suối \n"
"khiến nhiều nơi ở tỉnh Lạng Sơn bị ngập \n"
"lụt. Lũ về bất ngờ gây rất nhiều khó khăn \n"
"cho người dân. Trong tình huống khẩn cấp này, \n"
"nhiều đoàn công tác của quân đội, công an địa \n"
"phương đã thức trắng đêm để tham gia cứu hộ, \n"
"cứu nạn, hỗ trợ bà con, theo TPO. \n",
size = 20)
anh = Picture(box1, "SinhvienVietnam.png")
cuaso.display()