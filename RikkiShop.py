print('=== Rikki Shop ===\n');

tong_tien = int(input('Nhập số tiền bạn có: '));

if tong_tien >= 500000:
    giam_gia = int(tong_tien * 0.1)
esle:   giam_gia = 0; 

tien_phai_tra = tong_tien - giam_gia;

print('\n'+'-'*50)
print(f'Hóa đơn của bạn')
print('-'*50)
print(f'Tổng tiền: {tong_tien:,} VND')
print(f'Giảm giá: {giam_gia:,} VND')
print(f'Tiền phải trả: {tien_phai_tra:,} VND')
print('-'*50)