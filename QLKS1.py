# ======================================================================
# ======================== IMPORT THƯ VIỆN ============================
# ======================================================================

import tkinter as tk
from tkinter import ttk, messagebox, Menu
import sqlite3
from datetime import datetime
import os
import pandas as pd
from tkinter import filedialog

# ======================== KẾT NỐI DATABASE ===========================

class DatabaseConnection:
    """Lớp xử lý kết nối và thao tác với SQLite database"""
    
    def __init__(self):
        self.conn = None
        self.cursor = None
        self.connect_db()
    
    def connect_db(self):
        """Thiết lập kết nối với SQLite database"""
        try:
            db_path = "QLKS.db"
            self.conn = sqlite3.connect(db_path)
            self.cursor = self.conn.cursor()
            print("Kết nối SQLite database thành công!")
            return True
            
        except Exception as e:
            print(f"Lỗi kết nối database: {e}")
            return False
    
    def execute_query(self, query, params=None):
        """Thực thi câu query SQL"""
        try:
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)
            return True
        except Exception as e:
            print(f"Lỗi thực thi query: {e}")
            return False
    
    def commit(self):
        """Lưu thay đổi vào database"""
        try:
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Lỗi commit: {e}")
            return False
    
    def create_tables(self):
        """Tạo các bảng cần thiết trong database"""
        # Tạo bảng NHANVIEN
        self.execute_query("""
            CREATE TABLE IF NOT EXISTS NHANVIEN (
                MANV VARCHAR(10) PRIMARY KEY,
                TENNV NVARCHAR(100),
                GIOITINH NVARCHAR(10),
                NAMSINH INTEGER,
                CHUCVU NVARCHAR(50),
                LUONG DECIMAL(12,2)
            )
        """)
        
        # Tạo bảng PHONG
        self.execute_query("""
            CREATE TABLE IF NOT EXISTS PHONG (
                MAP VARCHAR(10) PRIMARY KEY,
                LOAIPHONG NVARCHAR(50),
                TINHTRANG NVARCHAR(50),
                GIAPHONG DECIMAL(12,2)
            )
        """)
        
        # Tạo bảng KHACHHANG
        self.execute_query("""
            CREATE TABLE IF NOT EXISTS KHACHHANG (
                MAKH VARCHAR(10) PRIMARY KEY,
                TENKH NVARCHAR(100),
                CCCD VARCHAR(20),
                SDT VARCHAR(15)
            )
        """)
        
        # Tạo bảng DATPHONG
        self.execute_query("""
            CREATE TABLE IF NOT EXISTS DATPHONG (
                MADP VARCHAR(10) PRIMARY KEY,
                MAKH VARCHAR(10),
                MAP VARCHAR(10),
                MANV VARCHAR(10),
                NGAYDEN DATE,
                NGAYDI DATE,
                FOREIGN KEY (MAKH) REFERENCES KHACHHANG(MAKH),
                FOREIGN KEY (MAP) REFERENCES PHONG(MAP),
                FOREIGN KEY (MANV) REFERENCES NHANVIEN(MANV)
            )
        """)
        
        self.commit()
    
    def insert_sample_data(self):
        """Chèn dữ liệu mẫu vào các bảng"""
        try:
            # Kiểm tra xem đã có dữ liệu chưa
            self.execute_query("SELECT COUNT(*) FROM NHANVIEN")
            if self.cursor.fetchone()[0] == 0:
                # Thêm dữ liệu nhân viên
                nhanvien_data = [
                    ('NV001', 'Nguyễn Văn An', 'Nam', 1990, 'Lễ Tân', 15000000),
                    ('NV002', 'Trần Thị Bình', 'Nữ', 1991, 'Quản lý', 25000000),
                    ('NV003', 'Lê Văn Cường', 'Nam', 1992, 'Phục vụ', 12000000),
                    ('NV004', 'Phạm Thị Dung', 'Nữ', 1993, 'Dọn phòng', 10000000),
                    ('NV005', 'Hoàng Văn Em', 'Nam', 1994, 'Bảo vệ', 9000000)
                ]
                self.cursor.executemany("INSERT INTO NHANVIEN VALUES (?, ?, ?, ?, ?, ?)", nhanvien_data)
                
                # Thêm dữ liệu phòng
                phong_data = [
                    ('P001', 'Phòng Đơn Deluxe', 'Trống', 2500000),
                    ('P002', 'Phòng Đơn Deluxe', 'Trống', 2500000),
                    ('P003', 'Phòng Đôi Superior', 'Trống', 3500000),
                    ('P004', 'Phòng Đôi Superior', 'Trống', 3500000),
                    ('P005', 'Phòng VIP Suite', 'Trống', 6000000),
                    ('P006', 'Phòng VIP Suite', 'Trống', 6000000),
                    ('P007', 'Phòng Gia Đình', 'Trống', 8000000),
                    ('P008', 'Phòng Presidential', 'Trống', 15000000)
                ]
                self.cursor.executemany("INSERT INTO PHONG VALUES (?, ?, ?, ?)", phong_data)
                
                # Thêm dữ liệu khách hàng
                khachhang_data = [
                    ('KH001', 'Nguyễn Văn Khách', '001123456789', '0901123456'),
                    ('KH002', 'Trần Thị Hương', '001123456788', '0901123457'),
                    ('KH003', 'Lê Văn Sơn', '001123456787', '0901123458'),
                    ('KH004', 'Phạm Thị Mai', '001123456786', '0901123459'),
                    ('KH005', 'Hoàng Văn Tùng', '001123456785', '0901123460')
                ]
                self.cursor.executemany("INSERT INTO KHACHHANG VALUES (?, ?, ?, ?)", khachhang_data)
                
                # Thêm dữ liệu đặt phòng mẫu
                datphong_data = [
                    ('DP001', 'KH001', 'P001', 'NV001', '2024-01-15', '2024-01-20'),
                    ('DP002', 'KH002', 'P003', 'NV002', '2024-02-10', '2024-02-15'),
                ]
                self.cursor.executemany("INSERT INTO DATPHONG (MADP, MAKH, MAP, MANV, NGAYDEN, NGAYDI) VALUES (?, ?, ?, ?, ?, ?)", datphong_data)
                
                # Cập nhật trạng thái phòng đã đặt
                self.execute_query("UPDATE PHONG SET TINHTRANG = 'Đã đặt' WHERE MAP IN ('P001', 'P003')")
                
                self.commit()
                print("Đã chèn dữ liệu mẫu thành công!")
                
        except Exception as e:
            print(f"Lỗi khi chèn dữ liệu mẫu: {e}")


# ======================== CÁC CHỨC NĂNG XỬ LÝ ========================

class HotelManagementFunctions:
    """Lớp chứa tất cả các chức năng xử lý nghiệp vụ khách sạn"""
    
    def __init__(self, db_connection):
        self.db = db_connection
    
    # ==================== ĐẶT PHÒNG ====================
    
    def them_datphong(self, madp, makh, maphong, manv, ngayden, ngaydi):
        """Thêm đặt phòng mới vào database"""
        try:
            # Kiểm tra mã đặt phòng đã tồn tại chưa
            self.db.execute_query("SELECT COUNT(*) FROM DATPHONG WHERE MADP = ?", (madp,))
            if self.db.cursor.fetchone()[0] > 0:
                return False, "Mã đặt phòng đã tồn tại!"
            
            # Kiểm tra phòng có trống không
            self.db.execute_query("SELECT TINHTRANG FROM PHONG WHERE MAP = ?", (maphong,))
            tinhtrang = self.db.cursor.fetchone()
            if tinhtrang and tinhtrang[0] != 'Trống':
                return False, "Phòng này đã được đặt hoặc đang bảo trì!"
            
            # Thêm đặt phòng mới
            query = """
                INSERT INTO DATPHONG (MADP, MAKH, MAP, MANV, NGAYDEN, NGAYDI)
                VALUES (?, ?, ?, ?, ?, ?)
            """
            if self.db.execute_query(query, (madp, makh, maphong, manv, ngayden, ngaydi)):
                # Cập nhật trạng thái phòng
                self.db.execute_query("UPDATE PHONG SET TINHTRANG = 'Đã đặt' WHERE MAP = ?", (maphong,))
                self.db.commit()
                return True, "Thêm đặt phòng thành công!"
            else:
                return False, "Lỗi khi thêm đặt phòng!"
                
        except Exception as e:
            return False, f"Lỗi: {str(e)}"
    
    def sua_datphong(self, madp, makh, maphong, manv, ngayden, ngaydi, old_maphong):
        """Cập nhật thông tin đặt phòng"""
        try:
            # Cập nhật trạng thái phòng cũ
            if old_maphong and old_maphong != maphong:
                self.db.execute_query("UPDATE PHONG SET TINHTRANG = 'Trống' WHERE MAP = ?", (old_maphong,))
            
            # Cập nhật đặt phòng
            query = """
                UPDATE DATPHONG 
                SET MAKH = ?, MAP = ?, MANV = ?, NGAYDEN = ?, NGAYDI = ? 
                WHERE MADP = ?
            """
            if self.db.execute_query(query, (makh, maphong, manv, ngayden, ngaydi, madp)):
                # Cập nhật trạng thái phòng mới
                self.db.execute_query("UPDATE PHONG SET TINHTRANG = 'Đã đặt' WHERE MAP = ?", (maphong,))
                self.db.commit()
                return True, "Cập nhật đặt phòng thành công!"
            else:
                return False, "Lỗi khi cập nhật đặt phòng!"
                
        except Exception as e:
            return False, f"Lỗi: {str(e)}"
    
    def xoa_datphong(self, madp, maphong):
        """Xóa đặt phòng khỏi database"""
        try:
            # Xóa đặt phòng
            self.db.execute_query("DELETE FROM DATPHONG WHERE MADP = ?", (madp,))
            
            # Cập nhật trạng thái phòng
            if maphong:
                self.db.execute_query("UPDATE PHONG SET TINHTRANG = 'Trống' WHERE MAP = ?", (maphong,))
            
            self.db.commit()
            return True, "Xóa đặt phòng thành công!"
            
        except Exception as e:
            return False, f"Lỗi: {str(e)}"
    
    # ==================== NHÂN VIÊN ====================
    
    def them_nhanvien(self, manv, tennv, gioitinh, namsinh, chucvu, luong):
        """Thêm nhân viên mới vào database"""
        try:
            # Kiểm tra mã nhân viên đã tồn tại chưa
            self.db.execute_query("SELECT COUNT(*) FROM NHANVIEN WHERE MANV = ?", (manv,))
            if self.db.cursor.fetchone()[0] > 0:
                return False, "Mã nhân viên đã tồn tại!"
            
            # Thêm nhân viên mới
            query = """
                INSERT INTO NHANVIEN (MANV, TENNV, GIOITINH, NAMSINH, CHUCVU, LUONG)
                VALUES (?, ?, ?, ?, ?, ?)
            """
            if self.db.execute_query(query, (manv, tennv, gioitinh, namsinh, chucvu, luong)):
                self.db.commit()
                return True, "Thêm nhân viên thành công!"
            else:
                return False, "Lỗi khi thêm nhân viên!"
                
        except Exception as e:
            return False, f"Lỗi: {str(e)}"
    
    def sua_nhanvien(self, manv, tennv, gioitinh, namsinh, chucvu, luong):
        """Cập nhật thông tin nhân viên"""
        try:
            query = """
                UPDATE NHANVIEN 
                SET TENNV = ?, GIOITINH = ?, NAMSINH = ?, CHUCVU = ?, LUONG = ? 
                WHERE MANV = ?
            """
            if self.db.execute_query(query, (tennv, gioitinh, namsinh, chucvu, luong, manv)):
                self.db.commit()
                return True, "Cập nhật nhân viên thành công!"
            else:
                return False, "Lỗi khi cập nhật nhân viên!"
                
        except Exception as e:
            return False, f"Lỗi: {str(e)}"
    
    def xoa_nhanvien(self, manv):
        """Xóa nhân viên khỏi database"""
        try:
            # Kiểm tra nhân viên có đang phục vụ đặt phòng không
            self.db.execute_query("SELECT COUNT(*) FROM DATPHONG WHERE MANV = ?", (manv,))
            if self.db.cursor.fetchone()[0] > 0:
                return False, "Không thể xóa! Nhân viên đang phục vụ đặt phòng."
            
            # Xóa nhân viên
            self.db.execute_query("DELETE FROM NHANVIEN WHERE MANV = ?", (manv,))
            self.db.commit()
            return True, "Xóa nhân viên thành công!"
            
        except Exception as e:
            return False, f"Lỗi: {str(e)}"
    
    # ==================== PHÒNG ====================
    
    def them_phong(self, maphong, loaiphong, tinhtrang, giaphong):
        """Thêm phòng mới vào database"""
        try:
            # Kiểm tra mã phòng đã tồn tại chưa
            self.db.execute_query("SELECT COUNT(*) FROM PHONG WHERE MAP = ?", (maphong,))
            if self.db.cursor.fetchone()[0] > 0:
                return False, "Mã phòng đã tồn tại!"
            
            # Thêm phòng mới
            query = """
                INSERT INTO PHONG (MAP, LOAIPHONG, TINHTRANG, GIAPHONG)
                VALUES (?, ?, ?, ?)
            """
            if self.db.execute_query(query, (maphong, loaiphong, tinhtrang, giaphong)):
                self.db.commit()
                return True, "Thêm phòng thành công!"
            else:
                return False, "Lỗi khi thêm phòng!"
                
        except Exception as e:
            return False, f"Lỗi: {str(e)}"
    
    def sua_phong(self, maphong, loaiphong, tinhtrang, giaphong):
        """Cập nhật thông tin phòng"""
        try:
            query = """
                UPDATE PHONG 
                SET LOAIPHONG = ?, TINHTRANG = ?, GIAPHONG = ? 
                WHERE MAP = ?
            """
            if self.db.execute_query(query, (loaiphong, tinhtrang, giaphong, maphong)):
                self.db.commit()
                return True, "Cập nhật phòng thành công!"
            else:
                return False, "Lỗi khi cập nhật phòng!"
                
        except Exception as e:
            return False, f"Lỗi: {str(e)}"
    
    def xoa_phong(self, maphong):
        """Xóa phòng khỏi database"""
        try:
            # Kiểm tra phòng có đang được đặt không
            self.db.execute_query("SELECT COUNT(*) FROM DATPHONG WHERE MAP = ?", (maphong,))
            if self.db.cursor.fetchone()[0] > 0:
                return False, "Không thể xóa! Phòng đang có khách đặt."
            
            # Xóa phòng
            self.db.execute_query("DELETE FROM PHONG WHERE MAP = ?", (maphong,))
            self.db.commit()
            return True, "Xóa phòng thành công!"
            
        except Exception as e:
            return False, f"Lỗi: {str(e)}"
    
    # ==================== KHÁCH HÀNG ====================
    
    def them_khachhang(self, makh, tenkh, cccd, sdt):
        """Thêm khách hàng mới vào database"""
        try:
            # Kiểm tra mã khách hàng đã tồn tại chưa
            self.db.execute_query("SELECT COUNT(*) FROM KHACHHANG WHERE MAKH = ?", (makh,))
            if self.db.cursor.fetchone()[0] > 0:
                return False, "Mã khách hàng đã tồn tại!"
            
            # Thêm khách hàng mới
            query = """
                INSERT INTO KHACHHANG (MAKH, TENKH, CCCD, SDT)
                VALUES (?, ?, ?, ?)
            """
            if self.db.execute_query(query, (makh, tenkh, cccd, sdt)):
                self.db.commit()
                return True, "Thêm khách hàng thành công!"
            else:
                return False, "Lỗi khi thêm khách hàng!"
                
        except Exception as e:
            return False, f"Lỗi: {str(e)}"
    
    def sua_khachhang(self, makh, tenkh, cccd, sdt):
        """Cập nhật thông tin khách hàng"""
        try:
            query = """
                UPDATE KHACHHANG 
                SET TENKH = ?, CCCD = ?, SDT = ? 
                WHERE MAKH = ?
            """
            if self.db.execute_query(query, (tenkh, cccd, sdt, makh)):
                self.db.commit()
                return True, "Cập nhật khách hàng thành công!"
            else:
                return False, "Lỗi khi cập nhật khách hàng!"
                
        except Exception as e:
            return False, f"Lỗi: {str(e)}"
    
    def xoa_khachhang(self, makh):
        """Xóa khách hàng khỏi database"""
        try:
            # Kiểm tra khách hàng có đặt phòng không
            self.db.execute_query("SELECT COUNT(*) FROM DATPHONG WHERE MAKH = ?", (makh,))
            if self.db.cursor.fetchone()[0] > 0:
                return False, "Không thể xóa! Khách hàng đang có đặt phòng."
            
            # Xóa khách hàng
            self.db.execute_query("DELETE FROM KHACHHANG WHERE MAKH = ?", (makh,))
            self.db.commit()
            return True, "Xóa khách hàng thành công!"
            
        except Exception as e:
            return False, f"Lỗi: {str(e)}"
    
    # ==================== TẢI DỮ LIỆU ====================
    
    def load_datphong(self):
        """Tải danh sách đặt phòng từ database"""
        try:
            query = """
            SELECT dp.MADP, dp.MAKH, kh.TENKH, dp.MAP, p.LOAIPHONG, 
                   dp.MANV, dp.NGAYDEN, dp.NGAYDI
            FROM DATPHONG dp
            LEFT JOIN KHACHHANG kh ON dp.MAKH = kh.MAKH
            LEFT JOIN PHONG p ON dp.MAP = p.MAP
            ORDER BY dp.NGAYDEN DESC
            """
            self.db.execute_query(query)
            rows = self.db.cursor.fetchall()
            
            # Xử lý ngày tháng
            processed_rows = []
            for row in rows:
                # Chuyển đổi ngày tháng thành string
                ngay_den = str(row[6]) if row[6] else ""
                ngay_di = str(row[7]) if row[7] else ""
                
                # Định dạng ngày nếu có thể
                if ngay_den:
                    try:
                        # Thử chuyển đổi từ string sang datetime
                        if 'T' in ngay_den:  # Định dạng ISO với timezone
                            ngay_den = datetime.fromisoformat(ngay_den.replace('Z', '+00:00')).strftime("%d/%m/%Y")
                        else:
                            ngay_den = datetime.strptime(ngay_den, "%Y-%m-%d").strftime("%d/%m/%Y")
                    except:
                        pass  # Giữ nguyên nếu không thể chuyển đổi
                
                if ngay_di:
                    try:
                        if 'T' in ngay_di:
                            ngay_di = datetime.fromisoformat(ngay_di.replace('Z', '+00:00')).strftime("%d/%m/%Y")
                        else:
                            ngay_di = datetime.strptime(ngay_di, "%Y-%m-%d").strftime("%d/%m/%Y")
                    except:
                        pass
                
                processed_rows.append((row[0], row[1], row[2], row[3], row[4], row[5], ngay_den, ngay_di))
            
            return processed_rows
            
        except Exception as e:
            print(f"Lỗi tải đặt phòng: {e}")
            return []
    
    def load_nhanvien(self):
        """Tải danh sách nhân viên từ database"""
        try:
            self.db.execute_query("SELECT MANV, TENNV, GIOITINH, NAMSINH, CHUCVU, LUONG FROM NHANVIEN ORDER BY MANV")
            rows = self.db.cursor.fetchall()
            
            # Định dạng lương
            processed_rows = []
            for row in rows:
                luong = row[5]
                if luong:
                    # Định dạng lương với dấu phân cách hàng nghìn
                    try:
                        luong_formatted = f"{int(luong):,}".replace(",", ".")
                    except:
                        luong_formatted = str(luong)
                else:
                    luong_formatted = "0"
                
                processed_rows.append((row[0], row[1], row[2], row[3], row[4], luong_formatted))
            
            return processed_rows
            
        except Exception as e:
            print(f"Lỗi tải nhân viên: {e}")
            return []
    
    def load_phong(self):
        """Tải danh sách phòng từ database"""
        try:
            self.db.execute_query("SELECT MAP, LOAIPHONG, TINHTRANG, GIAPHONG FROM PHONG ORDER BY MAP")
            rows = self.db.cursor.fetchall()
            
            # Định dạng giá phòng
            processed_rows = []
            for row in rows:
                giaphong = row[3]
                if giaphong:
                    # Định dạng giá với dấu phân cách hàng nghìn
                    try:
                        gia_formatted = f"{int(giaphong):,}".replace(",", ".")
                    except:
                        gia_formatted = str(giaphong)
                else:
                    gia_formatted = "0"
                
                processed_rows.append((row[0], row[1], row[2], gia_formatted))
            
            return processed_rows
            
        except Exception as e:
            print(f"Lỗi tải phòng: {e}")
            return []
    
    def load_khachhang(self):
        """Tải danh sách khách hàng từ database"""
        try:
            self.db.execute_query("SELECT MAKH, TENKH, CCCD, SDT FROM KHACHHANG ORDER BY MAKH")
            return self.db.cursor.fetchall()
        except Exception as e:
            print(f"Lỗi tải khách hàng: {e}")
            return []
    
    def load_makh(self):
        """Tải danh sách mã khách hàng từ database"""
        try:
            self.db.execute_query("SELECT MAKH, TENKH FROM KHACHHANG ORDER BY MAKH")
            return self.db.cursor.fetchall()
        except Exception as e:
            print(f"Lỗi tải mã KH: {e}")
            return []
    
    def load_maphong(self):
        """Tải danh sách mã phòng từ database"""
        try:
            self.db.execute_query("SELECT MAP, LOAIPHONG FROM PHONG WHERE TINHTRANG = 'Trống' ORDER BY MAP")
            return self.db.cursor.fetchall()
        except Exception as e:
            print(f"Lỗi tải mã phòng: {e}")
            return []
    
    def load_manv(self):
        """Tải danh sách mã nhân viên từ database"""
        try:
            self.db.execute_query("SELECT MANV, TENNV FROM NHANVIEN ORDER BY MANV")
            return self.db.cursor.fetchall()
        except Exception as e:
            print(f"Lỗi tải mã NV: {e}")
            return []
    
    def load_chucvu(self):
        """Tải danh sách chức vụ từ database"""
        try:
            self.db.execute_query("SELECT DISTINCT CHUCVU FROM NHANVIEN ORDER BY CHUCVU")
            return [row[0] for row in self.db.cursor.fetchall()]
        except Exception as e:
            print(f"Lỗi tải chức vụ: {e}")
            return []
    
    def load_loaiphong(self):
        """Tải danh sách loại phòng từ database"""
        try:
            self.db.execute_query("SELECT DISTINCT LOAIPHONG FROM PHONG ORDER BY LOAIPHONG")
            return [row[0] for row in self.db.cursor.fetchall()]
        except Exception as e:
            print(f"Lỗi tải loại phòng: {e}")
            return []
    
    # ==================== XUẤT EXCEL ====================
    
    def export_to_excel(self, table_name, file_path):
        """Xuất dữ liệu từ bảng database ra file Excel"""
        try:
            # Truy vấn dữ liệu từ bảng
            query = f"SELECT * FROM {table_name}"
            self.db.execute_query(query)
            rows = self.db.cursor.fetchall()
            
            # Lấy tên cột
            self.db.cursor.execute(f"PRAGMA table_info({table_name})")
            columns_info = self.db.cursor.fetchall()
            column_names = [col[1] for col in columns_info]
            
            # Tạo DataFrame
            df = pd.DataFrame(rows, columns=column_names)
            
            # Xuất ra Excel
            df.to_excel(file_path, index=False, engine='openpyxl')
            return True, f"Đã xuất dữ liệu ra {file_path}"
            
        except Exception as e:
            return False, f"Lỗi xuất Excel: {str(e)}"


# ======================================================================
# =========================== GIAO DIỆN ================================
# ======================================================================

class HotelManagementApp:
    """Lớp chính tạo giao diện người dùng"""
    
    def __init__(self, root):
        self.root = root
        self.current_module = None
        self.setup_window()
        self.setup_database()
        self.setup_colors()
        self.setup_styles()
        
        if self.db.conn:
            self.create_main_interface()
            self.setup_menu()
        else:
            self.show_error_screen()
    
    # ==================== THIẾT LẬP CƠ BẢN ====================
    
    def setup_window(self):
        """Thiết lập cửa sổ chính"""
        self.root.title("OCEAN VIEW - HỆ THỐNG QUẢN LÝ KHÁCH SẠN 5 SAO")
        self.root.geometry("1400x850")
        self.root.configure(bg='#F8F9FA')
    
    def setup_database(self):
        """Khởi tạo kết nối database và các chức năng"""
        self.db = DatabaseConnection()
        if self.db.conn:
            self.db.create_tables()
            self.db.insert_sample_data()
        self.functions = HotelManagementFunctions(self.db)
    
    def setup_colors(self):
        """Thiết lập bảng màu sang trọng cho khách sạn"""
        self.colors = {
            'primary': '#2C3E50',        # Xanh đen sang trọng
            'secondary': '#3498DB',      # Xanh dương nhạt
            'accent': '#1ABC9C',         # Xanh ngọc bích
            'gold': '#F1C40F',           # Vàng nhạt thanh lịch
            'light_gold': '#F9E79F',     # Vàng kem
            'white': '#FFFFFF',          # Trắng tinh khiết
            'light_gray': '#F8F9FA',     # Xám nhạt nền
            'medium_gray': '#ECF0F1',    # Xám trung
            'dark_gray': '#BDC3C7',      # Xám đậm
            'cream': '#FEF9E7',          # Kem nhẹ
            'text_dark': '#2C3E50',      # Chữ xanh đen
            'text_light': '#7F8C8D',     # Chữ xám
            'success': '#27AE60',        # Xanh lá thành công
            'warning': '#E67E22',        # Cam cảnh báo
            'error': '#E74C3C',          # Đỏ lỗi
            'ocean_blue': '#2980B9',     # Xanh đại dương
            'sky_blue': '#3498DB',       # Xanh trời
            'sand': '#F7DC6F',           # Màu cát
            'seafoam': '#A3E4D7'         # Xanh sóng biển
        }
    
    def setup_styles(self):
        """Thiết lập styles cho các widget"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Font chữ Times New Roman
        self.font_normal = ('Times New Roman', 10)
        self.font_bold = ('Times New Roman', 10, 'bold')
        self.font_title = ('Times New Roman', 20, 'bold')
        self.font_tab = ('Times New Roman', 11, 'bold')
        
        # Configure các style
        self._configure_styles(style)
    
    def _configure_styles(self, style):
        """Cấu hình chi tiết các style"""
        # Main frames
        style.configure('Main.TFrame', background=self.colors['light_gray'])
        
        # Notebook
        style.configure('Custom.TNotebook', background=self.colors['white'], borderwidth=0)
        style.configure('Custom.TNotebook.Tab',
                       background=self.colors['medium_gray'],
                       foreground=self.colors['text_dark'],
                       padding=[20, 10],
                       font=self.font_tab,
                       borderwidth=1,
                       relief='flat')
        style.map('Custom.TNotebook.Tab',
                 background=[('selected', self.colors['white']),
                           ('active', self.colors['light_gray'])],
                 foreground=[('selected', self.colors['ocean_blue']),
                           ('active', self.colors['text_dark'])])
        
        # Labelframes
        style.configure('Royal.TLabelframe',
                       background=self.colors['white'],
                       foreground=self.colors['ocean_blue'],
                       bordercolor=self.colors['medium_gray'],
                       borderwidth=2,
                       font=self.font_bold,
                       relief='solid')
        
        # Labels
        style.configure('Royal.TLabel',
                       background=self.colors['white'],
                       foreground=self.colors['text_dark'],
                       font=self.font_normal)
        
        # Entries
        style.configure('Royal.TEntry',
                       fieldbackground=self.colors['white'],
                       foreground=self.colors['text_dark'],
                       font=self.font_normal,
                       bordercolor=self.colors['dark_gray'],
                       lightcolor=self.colors['dark_gray'],
                       darkcolor=self.colors['dark_gray'])
        
        # Comboboxes
        style.configure('Royal.TCombobox',
                       fieldbackground=self.colors['white'],
                       background=self.colors['white'],
                       foreground=self.colors['text_dark'],
                       font=self.font_normal)
        
        # Buttons - Nút chính (màu xanh đại dương)
        style.configure('Ocean.TButton',
                       background=self.colors['ocean_blue'],
                       foreground=self.colors['white'],
                       font=self.font_bold,
                       padding=[15, 8],
                       borderwidth=0,
                       focusthickness=0,
                       focuscolor='none')
        style.map('Ocean.TButton',
                 background=[('active', self.colors['sky_blue']),
                           ('pressed', self.colors['primary'])])

        # Buttons - Nút phụ (màu xanh ngọc)
        style.configure('Teal.TButton',
                       background=self.colors['accent'],
                       foreground=self.colors['white'],
                       font=self.font_bold,
                       padding=[15, 8],
                       borderwidth=0)
        style.map('Teal.TButton',
                 background=[('active', '#48C9B0'),
                           ('pressed', '#16A085')])

        # Buttons - Nút cảnh báo (màu vàng)
        style.configure('Gold.TButton',
                       background=self.colors['gold'],
                       foreground=self.colors['text_dark'],
                       font=self.font_bold,
                       padding=[15, 8],
                       borderwidth=0)
        style.map('Gold.TButton',
                 background=[('active', self.colors['light_gold']),
                           ('pressed', '#D4AC0D')])

        # Buttons - Nút nguy hiểm (màu đỏ)
        style.configure('Danger.TButton',
                       background=self.colors['error'],
                       foreground=self.colors['white'],
                       font=self.font_bold,
                       padding=[15, 8],
                       borderwidth=0)
        style.map('Danger.TButton',
                 background=[('active', '#EC7063'),
                           ('pressed', '#CB4335')])
        
        # Treeview
        style.configure('Royal.Treeview',
                       background=self.colors['white'],
                       foreground=self.colors['text_dark'],
                       fieldbackground=self.colors['white'],
                       rowheight=28,
                       font=self.font_normal,
                       borderwidth=1,
                       relief='solid')
        style.configure('Royal.Treeview.Heading',
                       background=self.colors['ocean_blue'],
                       foreground=self.colors['white'],
                       font=self.font_bold,
                       relief='flat')
        style.map('Royal.Treeview',
                 background=[('selected', self.colors['seafoam'])],
                 foreground=[('selected', self.colors['text_dark'])])
    
    def setup_menu(self):
        """Tạo menu chính cho ứng dụng"""
        menubar = Menu(self.root)
        self.root.config(menu=menubar)
        
        # Menu Quản lý
        management_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="🏨 QUẢN LÝ", menu=management_menu)
        management_menu.add_command(label="📋 Đặt phòng", command=self.show_datphong_module)
        management_menu.add_command(label="👔 Nhân viên", command=self.show_nhanvien_module)
        management_menu.add_command(label="🛏️ Phòng", command=self.show_phong_module)
        management_menu.add_command(label="👥 Khách hàng", command=self.show_khachhang_module)
        management_menu.add_separator()
        management_menu.add_command(label="🚪 Thoát", command=self.root.quit)
        
        # Menu Xuất Excel
        export_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="📊 XUẤT EXCEL", menu=export_menu)
        export_menu.add_command(label="📋 Xuất đặt phòng", command=lambda: self.export_excel('DATPHONG'))
        export_menu.add_command(label="👔 Xuất nhân viên", command=lambda: self.export_excel('NHANVIEN'))
        export_menu.add_command(label="🛏️ Xuất phòng", command=lambda: self.export_excel('PHONG'))
        export_menu.add_command(label="👥 Xuất khách hàng", command=lambda: self.export_excel('KHACHHANG'))
        export_menu.add_separator()
        export_menu.add_command(label="📁 Xuất tất cả", command=self.export_all_excel)
        
        # Menu Hệ thống
        system_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="⚙️ HỆ THỐNG", menu=system_menu)
        system_menu.add_command(label="🔄 Làm mới dữ liệu", command=self.refresh_data)
        system_menu.add_command(label="📊 Thống kê", command=self.show_statistics)
        system_menu.add_separator()
        system_menu.add_command(label="ℹ️ Thông tin", command=self.show_about)
        system_menu.add_command(label="❓ Trợ giúp", command=self.show_help)
    
    def show_error_screen(self):
        """Hiển thị màn hình lỗi khi không kết nối được database"""
        error_frame = tk.Frame(self.root, bg=self.colors['white'])
        error_frame.pack(expand=True, fill='both')
        
        error_label = tk.Label(error_frame, 
                             text="⚠️ KHÔNG THỂ KẾT NỐI DATABASE!\nVui lòng kiểm tra kết nối và thử lại.",
                             font=("Times New Roman", 14, "bold"), 
                             fg=self.colors['error'], 
                             bg=self.colors['white'],
                             pady=20)
        error_label.pack(expand=True)
        
        retry_button = tk.Button(error_frame, text="Thử kết nối lại",
                               command=self.retry_connection,
                               font=("Times New Roman", 12, "bold"), 
                               bg=self.colors['ocean_blue'], 
                               fg=self.colors['white'],
                               padx=20,
                               pady=10,
                               relief='flat',
                               cursor='hand2')
        retry_button.pack(pady=10)
    
    def retry_connection(self):
        """Thử kết nối lại database"""
        for widget in self.root.winfo_children():
            widget.destroy()
        
        self.setup_database()
        if self.db.conn:
            self.create_main_interface()
            self.setup_menu()
        else:
            self.show_error_screen()
    
    # ==================== GIAO DIỆN CHÍNH ====================
    
    def create_main_interface(self):
        """Tạo giao diện chính"""
        self.create_header()
        self.create_main_content()
        self.create_status_bar()
    
    def create_header(self):
        """Tạo header của ứng dụng"""
        header_frame = tk.Frame(self.root, bg=self.colors['white'], height=120)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        # Container cho nội dung header
        header_content = tk.Frame(header_frame, bg=self.colors['white'])
        header_content.pack(expand=True, fill='both', padx=40)
        
        # Logo và tiêu đề bên trái
        left_header = tk.Frame(header_content, bg=self.colors['white'])
        left_header.pack(side=tk.LEFT, fill='y')
        
        # Tiêu đề chính với icon
        title_container = tk.Frame(left_header, bg=self.colors['white'])
        title_container.pack(expand=True)
        
        # Icon khách sạn
        icon_label = tk.Label(title_container, text="🏨", 
                            font=("Times New Roman", 28), 
                            bg=self.colors['white'], 
                            fg=self.colors['ocean_blue'])
        icon_label.pack(side=tk.LEFT, padx=(0, 10))
        
        # Tiêu đề
        title_text = tk.Frame(title_container, bg=self.colors['white'])
        title_text.pack(side=tk.LEFT)
        
        title_label = tk.Label(title_text, 
                              text="OCEAN VIEW RESORT", 
                              font=("Times New Roman", 24, "bold"), 
                              bg=self.colors['white'], 
                              fg=self.colors['primary'])
        title_label.pack(anchor='w')
        
        subtitle_label = tk.Label(title_text,
                                 text="Hệ thống quản lý khách sạn 5 sao",
                                 font=("Times New Roman", 11),
                                 bg=self.colors['white'],
                                 fg=self.colors['text_light'])
        subtitle_label.pack(anchor='w')
        
        # Thông tin bên phải
        right_header = tk.Frame(header_content, bg=self.colors['white'])
        right_header.pack(side=tk.RIGHT, fill='y')
        
        # Ngày giờ hiện tại
        time_frame = tk.Frame(right_header, bg=self.colors['white'])
        time_frame.pack(pady=5)
        
        time_icon = tk.Label(time_frame, text="🕒", 
                           font=("Times New Roman", 12), 
                           bg=self.colors['white'], 
                           fg=self.colors['accent'])
        time_icon.pack(side=tk.LEFT, padx=(0, 5))
        
        self.time_label = tk.Label(time_frame,
                                  text=datetime.now().strftime("%A, %d %B %Y | %H:%M"),
                                  font=("Times New Roman", 10),
                                  bg=self.colors['white'],
                                  fg=self.colors['text_dark'])
        self.time_label.pack(side=tk.LEFT)
        
        # Đường kẻ ngăn cách
        separator = tk.Frame(header_frame, height=1, bg=self.colors['medium_gray'])
        separator.pack(fill=tk.X, side=tk.BOTTOM)
        
        # Cập nhật thời gian mỗi giây
        self.update_time()
    
    def update_time(self):
        """Cập nhật thời gian hiện tại"""
        current_time = datetime.now().strftime("%A, %d %B %Y | %H:%M")
        self.time_label.config(text=current_time)
        self.root.after(1000, self.update_time)
    
    def create_main_content(self):
        """Tạo vùng nội dung chính"""
        self.main_content = tk.Frame(self.root, bg=self.colors['light_gray'])
        self.main_content.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Hiển thị màn hình chào mừng ban đầu
        self.show_welcome_screen()
    
    def show_welcome_screen(self):
        """Hiển thị màn hình chào mừng"""
        self.clear_main_content()
        
        welcome_frame = tk.Frame(self.main_content, bg=self.colors['white'])
        welcome_frame.pack(expand=True, fill='both')
        
        # Container chính
        container = tk.Frame(welcome_frame, bg=self.colors['white'])
        container.pack(expand=True, fill='both', padx=100, pady=100)
        
        # Icon lớn
        icon_label = tk.Label(container, text="🏨", 
                            font=("Times New Roman", 120), 
                            bg=self.colors['white'], 
                            fg=self.colors['ocean_blue'])
        icon_label.pack(pady=(0, 30))
        
        # Tiêu đề chào mừng
        welcome_label = tk.Label(container, 
                               text="CHÀO MỪNG ĐẾN HỆ THỐNG\nQUẢN LÝ KHÁCH SẠN OCEAN VIEW",
                               font=("Times New Roman", 28, "bold"), 
                               bg=self.colors['white'], 
                               fg=self.colors['primary'],
                               justify='center')
        welcome_label.pack(pady=(0, 20))
        
        # Mô tả
        desc_label = tk.Label(container,
                             text="""Vui lòng chọn chức năng từ menu trên cùng để bắt đầu sử dụng hệ thống:

🏨 QUẢN LÝ - Quản lý các chức năng chính của khách sạn
📊 XUẤT EXCEL - Xuất dữ liệu ra file Excel
⚙️ HỆ THỐNG - Các chức năng hệ thống và thông tin""",
                             font=("Times New Roman", 12),
                             bg=self.colors['white'],
                             fg=self.colors['text_light'],
                             justify='left')
        desc_label.pack(pady=20)
        
        # Quick access buttons
        quick_frame = tk.Frame(container, bg=self.colors['white'])
        quick_frame.pack(pady=50)
        
        buttons = [
            ("📋 ĐẶT PHÒNG", self.show_datphong_module, self.colors['ocean_blue']),
            ("👔 NHÂN VIÊN", self.show_nhanvien_module, self.colors['accent']),
            ("🛏️ PHÒNG", self.show_phong_module, self.colors['gold']),
            ("👥 KHÁCH HÀNG", self.show_khachhang_module, self.colors['warning']),
        ]
        
        for text, command, color in buttons:
            btn = tk.Button(quick_frame, text=text, command=command,
                          font=("Times New Roman", 11, "bold"),
                          bg=color, fg='white',
                          padx=25, pady=12,
                          relief='flat', cursor='hand2')
            btn.pack(side=tk.LEFT, padx=10)
    
    def clear_main_content(self):
        """Xóa nội dung hiện tại trong main_content"""
        for widget in self.main_content.winfo_children():
            widget.destroy()
    
    def create_status_bar(self):
        """Tạo thanh trạng thái"""
        status_frame = tk.Frame(self.root, bg=self.colors['white'], height=40)
        status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        status_frame.pack_propagate(False)
        
        # Đường kẻ trên
        top_line = tk.Frame(status_frame, height=1, bg=self.colors['medium_gray'])
        top_line.pack(fill=tk.X)
        
        # Nội dung status bar
        status_content = tk.Frame(status_frame, bg=self.colors['white'])
        status_content.pack(expand=True, fill='both', padx=20)
        
        # Thông tin bên trái
        left_status = tk.Frame(status_content, bg=self.colors['white'])
        left_status.pack(side=tk.LEFT, fill='y')
        
        self.status_icon = tk.Label(left_status, text="✅", 
                                   font=("Times New Roman", 10), 
                                   bg=self.colors['white'], 
                                   fg=self.colors['success'])
        self.status_icon.pack(side=tk.LEFT, padx=(0, 8))
        
        self.status_label = tk.Label(left_status, 
                                    text="Hệ thống đang hoạt động ổn định",
                                    font=("Times New Roman", 9),
                                    bg=self.colors['white'],
                                    fg=self.colors['text_light'])
        self.status_label.pack(side=tk.LEFT)
        
        # Thông tin module hiện tại
        self.current_module_label = tk.Label(status_content,
                                           text="Màn hình chào mừng",
                                           font=("Times New Roman", 9),
                                           bg=self.colors['white'],
                                           fg=self.colors['ocean_blue'])
        self.current_module_label.pack(side=tk.LEFT, padx=50)
        
        # Thông tin bên phải
        right_status = tk.Frame(status_content, bg=self.colors['white'])
        right_status.pack(side=tk.RIGHT, fill='y')
        
        version_label = tk.Label(right_status,
                               text="OCEAN VIEW v2.0 © 2024",
                               font=("Times New Roman", 9),
                               bg=self.colors['white'],
                               fg=self.colors['text_light'])
        version_label.pack(side=tk.LEFT, padx=(0, 15))
        
        user_label = tk.Label(right_status,
                            text="👤 Quản trị hệ thống",
                            font=("Times New Roman", 9),
                            bg=self.colors['white'],
                            fg=self.colors['text_dark'])
        user_label.pack(side=tk.LEFT)
    
    def update_status(self, status_text, status_type="success"):
        """Cập nhật trạng thái hệ thống"""
        if status_type == "success":
            self.status_icon.config(text="✅", fg=self.colors['success'])
            self.status_label.config(text=status_text, fg=self.colors['text_light'])
        elif status_type == "warning":
            self.status_icon.config(text="⚠️", fg=self.colors['warning'])
            self.status_label.config(text=status_text, fg=self.colors['warning'])
        elif status_type == "error":
            self.status_icon.config(text="❌", fg=self.colors['error'])
            self.status_label.config(text=status_text, fg=self.colors['error'])
    
    def update_module_label(self, module_name):
        """Cập nhật nhãn module hiện tại"""
        self.current_module_label.config(text=module_name)
    
    # ==================== HIỂN THỊ CÁC MODULE ====================
    
    def show_datphong_module(self):
        """Hiển thị module đặt phòng"""
        self.clear_main_content()
        self.current_module = "datphong"
        self.update_module_label("Module: Quản lý đặt phòng")
        self.update_status("Đang tải dữ liệu đặt phòng...")
        
        # Container chính
        container = tk.Frame(self.main_content, bg=self.colors['light_gray'])
        container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Tiêu đề module
        title_frame = tk.Frame(container, bg=self.colors['light_gray'])
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = tk.Label(title_frame, 
                              text="📋 QUẢN LÝ ĐẶT PHÒNG",
                              font=("Times New Roman", 18, "bold"),
                              bg=self.colors['light_gray'],
                              fg=self.colors['primary'])
        title_label.pack(side=tk.LEFT)
        
        # Nút quay lại
        back_button = tk.Button(title_frame, text="🔙 Quay lại",
                              command=self.show_welcome_screen,
                              font=("Times New Roman", 10),
                              bg=self.colors['medium_gray'],
                              fg=self.colors['text_dark'],
                              relief='flat',
                              cursor='hand2')
        back_button.pack(side=tk.RIGHT)
        
        # Container chia đôi
        content_frame = tk.Frame(container, bg=self.colors['light_gray'])
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Bên trái - Form nhập liệu
        left_container = tk.Frame(content_frame, bg=self.colors['light_gray'])
        left_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Tạo khung thông tin đặt phòng
        form_section = ttk.LabelFrame(left_container, text="📋 THÔNG TIN ĐẶT PHÒNG", 
                                     style='Royal.TLabelframe', padding=15)
        form_section.pack(fill=tk.BOTH, expand=True)
        
        # Form content
        form_content = tk.Frame(form_section, bg=self.colors['white'])
        form_content.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Tạo khung nhập mã đặt phòng
        ttk.Label(form_content, text="Mã đặt phòng:", style='Royal.TLabel').grid(row=0, column=0, sticky='w', pady=8)
        self.ma_dp_entry = ttk.Entry(form_content, width=25, style='Royal.TEntry', font=self.font_normal)
        self.ma_dp_entry.grid(row=0, column=1, pady=8, padx=(10, 0))
        
        # Tạo combobox chọn khách hàng
        ttk.Label(form_content, text="Khách hàng:", style='Royal.TLabel').grid(row=1, column=0, sticky='w', pady=8)
        self.ma_kh_combobox = ttk.Combobox(form_content, width=22, style='Royal.TCombobox', font=self.font_normal)
        self.ma_kh_combobox.grid(row=1, column=1, pady=8, padx=(10, 0))
        
        # Tạo combobox chọn phòng
        ttk.Label(form_content, text="Phòng:", style='Royal.TLabel').grid(row=2, column=0, sticky='w', pady=8)
        self.ma_phong_combobox = ttk.Combobox(form_content, width=22, style='Royal.TCombobox', font=self.font_normal)
        self.ma_phong_combobox.grid(row=2, column=1, pady=8, padx=(10, 0))
        
        # Tạo combobox chọn nhân viên
        ttk.Label(form_content, text="Nhân viên:", style='Royal.TLabel').grid(row=3, column=0, sticky='w', pady=8)
        self.ma_nv_combobox = ttk.Combobox(form_content, width=22, style='Royal.TCombobox', font=self.font_normal)
        self.ma_nv_combobox.grid(row=3, column=1, pady=8, padx=(10, 0))
        
        # Tạo khung nhập ngày đến
        ttk.Label(form_content, text="Ngày đến (yyyy-mm-dd):", style='Royal.TLabel').grid(row=4, column=0, sticky='w', pady=8)
        self.ngay_den_entry = ttk.Entry(form_content, width=25, style='Royal.TEntry', font=self.font_normal)
        self.ngay_den_entry.grid(row=4, column=1, pady=8, padx=(10, 0))
        self.ngay_den_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
        # Tạo khung nhập ngày đi
        ttk.Label(form_content, text="Ngày đi (yyyy-mm-dd):", style='Royal.TLabel').grid(row=5, column=0, sticky='w', pady=8)
        self.ngay_di_entry = ttk.Entry(form_content, width=25, style='Royal.TEntry', font=self.font_normal)
        self.ngay_di_entry.grid(row=5, column=1, pady=8, padx=(10, 0))
        self.ngay_di_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
        # Biến lưu mã phòng cũ
        self.old_maphong = None
        
        # Tạo các nút chức năng
        button_frame = tk.Frame(form_content, bg=self.colors['white'])
        button_frame.grid(row=6, column=0, columnspan=2, pady=25)
        
        buttons = [
            ("➕ Thêm mới", self.them_datphong, 'Teal.TButton'),
            ("💾 Lưu thông tin", self.luu_datphong, 'Ocean.TButton'),
            ("✏️ Cập nhật", self.sua_datphong, 'Gold.TButton'),
            ("❌ Hủy bỏ", self.huy_thaotac_datphong, 'Danger.TButton'),
            ("🗑️ Xóa", self.xoa_datphong, 'Danger.TButton'),
        ]
        
        for text, command, style in buttons:
            btn = ttk.Button(button_frame, text=text, command=command, style=style)
            btn.pack(side=tk.LEFT, padx=5, pady=5, fill=tk.X, expand=True)
        
        # Bên phải - Danh sách
        right_container = tk.Frame(content_frame, bg=self.colors['light_gray'])
        right_container.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Tạo khung danh sách đặt phòng
        list_section = ttk.LabelFrame(right_container, text="📊 DANH SÁCH ĐẶT PHÒNG", 
                                     style='Royal.TLabelframe', padding=15)
        list_section.pack(fill=tk.BOTH, expand=True)
        
        # Treeview với scrollbar
        list_content = tk.Frame(list_section, bg=self.colors['white'])
        list_content.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Tạo Treeview hiển thị danh sách đặt phòng
        columns = ("Mã DP", "Mã KH", "Tên KH", "Mã Phòng", "Loại Phòng", "Mã NV", "Ngày đến", "Ngày đi")
        self.tree_datphong = ttk.Treeview(list_content, columns=columns, show="headings", 
                                         height=20, style='Royal.Treeview')
        
        # Định dạng cột
        column_widths = {"Mã DP": 100, "Mã KH": 100, "Tên KH": 150, "Mã Phòng": 100, 
                        "Loại Phòng": 140, "Mã NV": 100, "Ngày đến": 120, "Ngày đi": 120}
        
        for col in columns:
            self.tree_datphong.heading(col, text=col, anchor='w')
            self.tree_datphong.column(col, width=column_widths.get(col, 120), anchor='w')
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_content, orient=tk.VERTICAL, 
                                 command=self.tree_datphong.yview)
        self.tree_datphong.configure(yscrollcommand=scrollbar.set)
        
        # Layout
        self.tree_datphong.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind sự kiện chọn dòng
        self.tree_datphong.bind('<<TreeviewSelect>>', self.on_datphong_select)
        
        # Tải dữ liệu
        self.load_datphong()
        self.refresh_datphong_comboboxes()
        self.update_status("Đã tải xong dữ liệu đặt phòng")
    
    def show_nhanvien_module(self):
        """Hiển thị module nhân viên"""
        self.clear_main_content()
        self.current_module = "nhanvien"
        self.update_module_label("Module: Quản lý nhân viên")
        self.update_status("Đang tải dữ liệu nhân viên...")
        
        # Container chính
        container = tk.Frame(self.main_content, bg=self.colors['light_gray'])
        container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Tiêu đề module
        title_frame = tk.Frame(container, bg=self.colors['light_gray'])
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = tk.Label(title_frame, 
                              text="👔 QUẢN LÝ NHÂN VIÊN",
                              font=("Times New Roman", 18, "bold"),
                              bg=self.colors['light_gray'],
                              fg=self.colors['primary'])
        title_label.pack(side=tk.LEFT)
        
        # Nút quay lại
        back_button = tk.Button(title_frame, text="🔙 Quay lại",
                              command=self.show_welcome_screen,
                              font=("Times New Roman", 10),
                              bg=self.colors['medium_gray'],
                              fg=self.colors['text_dark'],
                              relief='flat',
                              cursor='hand2')
        back_button.pack(side=tk.RIGHT)
        
        # Container chia đôi
        content_frame = tk.Frame(container, bg=self.colors['light_gray'])
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Bên trái - Form nhập liệu
        left_container = tk.Frame(content_frame, bg=self.colors['light_gray'])
        left_container.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Tạo khung thông tin nhân viên
        form_section = ttk.LabelFrame(left_container, text="👔 THÔNG TIN NHÂN VIÊN", 
                                     style='Royal.TLabelframe', padding=15)
        form_section.pack(fill=tk.BOTH, expand=True)
        
        # Form content
        form_content = tk.Frame(form_section, bg=self.colors['white'])
        form_content.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Tạo khung nhập mã nhân viên
        ttk.Label(form_content, text="Mã NV:", style='Royal.TLabel').grid(row=0, column=0, sticky='w', pady=10)
        self.ma_nv_entry = ttk.Entry(form_content, width=25, style='Royal.TEntry', font=self.font_normal)
        self.ma_nv_entry.grid(row=0, column=1, pady=10, padx=(10, 0))
        
        # Tạo khung nhập tên nhân viên
        ttk.Label(form_content, text="Tên NV:", style='Royal.TLabel').grid(row=1, column=0, sticky='w', pady=10)
        self.ten_nv_entry = ttk.Entry(form_content, width=25, style='Royal.TEntry', font=self.font_normal)
        self.ten_nv_entry.grid(row=1, column=1, pady=10, padx=(10, 0))
        
        # Tạo combobox chọn giới tính
        ttk.Label(form_content, text="Giới tính:", style='Royal.TLabel').grid(row=2, column=0, sticky='w', pady=10)
        self.gioi_tinh_combobox = ttk.Combobox(form_content, width=22, 
                                              values=['Nam', 'Nữ'],
                                              style='Royal.TCombobox', font=self.font_normal)
        self.gioi_tinh_combobox.grid(row=2, column=1, pady=10, padx=(10, 0))
        
        # Tạo khung nhập năm sinh
        ttk.Label(form_content, text="Năm sinh:", style='Royal.TLabel').grid(row=3, column=0, sticky='w', pady=10)
        self.nam_sinh_entry = ttk.Entry(form_content, width=25, style='Royal.TEntry', font=self.font_normal)
        self.nam_sinh_entry.grid(row=3, column=1, pady=10, padx=(10, 0))
        
        # Tạo combobox chọn chức vụ
        ttk.Label(form_content, text="Chức vụ:", style='Royal.TLabel').grid(row=4, column=0, sticky='w', pady=10)
        self.chuc_vu_combobox = ttk.Combobox(form_content, width=22, style='Royal.TCombobox', font=self.font_normal)
        self.chuc_vu_combobox.grid(row=4, column=1, pady=10, padx=(10, 0))
        
        # Tạo khung nhập lương
        ttk.Label(form_content, text="Lương (VNĐ):", style='Royal.TLabel').grid(row=5, column=0, sticky='w', pady=10)
        self.luong_entry = ttk.Entry(form_content, width=25, style='Royal.TEntry', font=self.font_normal)
        self.luong_entry.grid(row=5, column=1, pady=10, padx=(10, 0))
        
        # Tạo các nút chức năng
        button_frame = tk.Frame(form_content, bg=self.colors['white'])
        button_frame.grid(row=6, column=0, columnspan=2, pady=25)
        
        buttons = [
            ("➕ Thêm mới", self.them_nhanvien, 'Teal.TButton'),
            ("💾 Lưu thông tin", self.luu_nhanvien, 'Ocean.TButton'),
            ("✏️ Cập nhật", self.sua_nhanvien, 'Gold.TButton'),
            ("❌ Hủy bỏ", self.huy_thaotac_nhanvien, 'Danger.TButton'),
            ("🗑️ Xóa", self.xoa_nhanvien, 'Danger.TButton'),
        ]
        
        for text, command, style in buttons:
            btn = ttk.Button(button_frame, text=text, command=command, style=style)
            btn.pack(side=tk.LEFT, padx=5, pady=5, fill=tk.X, expand=True)
        
        # Bên phải - Danh sách
        left_container = tk.Frame(content_frame, bg=self.colors['light_gray'])
        left_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Tạo khung danh sách nhân viên
        list_section = ttk.LabelFrame(left_container, text="📊 DANH SÁCH NHÂN VIÊN", 
                                     style='Royal.TLabelframe', padding=15)
        list_section.pack(fill=tk.BOTH, expand=True)
        
        # Treeview với scrollbar
        list_content = tk.Frame(list_section, bg=self.colors['white'])
        list_content.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Tạo Treeview hiển thị danh sách nhân viên
        columns = ("Mã NV", "Tên NV", "Giới tính", "Năm sinh", "Chức vụ", "Lương")
        self.tree_nhanvien = ttk.Treeview(list_content, columns=columns, show="headings", 
                                         height=20, style='Royal.Treeview')
        
        # Định dạng cột
        column_widths = {"Mã NV": 100, "Tên NV": 180, "Giới tính": 100, "Năm sinh": 100, 
                        "Chức vụ": 150, "Lương": 150}
        
        for col in columns:
            self.tree_nhanvien.heading(col, text=col, anchor='w')
            self.tree_nhanvien.column(col, width=column_widths.get(col, 120), anchor='w')
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_content, orient=tk.VERTICAL, 
                                 command=self.tree_nhanvien.yview)
        self.tree_nhanvien.configure(yscrollcommand=scrollbar.set)
        
        # Layout
        self.tree_nhanvien.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.LEFT, fill=tk.Y)
        
        # Bind sự kiện chọn dòng
        self.tree_nhanvien.bind('<<TreeviewSelect>>', self.on_nhanvien_select)
        
        # Tải dữ liệu
        self.load_nhanvien()
        self.refresh_chucvu_combobox()
        self.update_status("Đã tải xong dữ liệu nhân viên")
    
    def show_phong_module(self):
        """Hiển thị module phòng"""
        self.clear_main_content()
        self.current_module = "phong"
        self.update_module_label("Module: Quản lý phòng")
        self.update_status("Đang tải dữ liệu phòng...")
        
        # Container chính
        container = tk.Frame(self.main_content, bg=self.colors['light_gray'])
        container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Tiêu đề module
        title_frame = tk.Frame(container, bg=self.colors['light_gray'])
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = tk.Label(title_frame, 
                              text="🛏️ QUẢN LÝ PHÒNG",
                              font=("Times New Roman", 18, "bold"),
                              bg=self.colors['light_gray'],
                              fg=self.colors['primary'])
        title_label.pack(side=tk.LEFT)
        
        # Nút quay lại
        back_button = tk.Button(title_frame, text="🔙 Quay lại",
                              command=self.show_welcome_screen,
                              font=("Times New Roman", 10),
                              bg=self.colors['medium_gray'],
                              fg=self.colors['text_dark'],
                              relief='flat',
                              cursor='hand2')
        back_button.pack(side=tk.RIGHT)
        
        # Container chia đôi
        content_frame = tk.Frame(container, bg=self.colors['light_gray'])
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Bên trái - Form nhập liệu
        left_container = tk.Frame(content_frame, bg=self.colors['light_gray'])
        left_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Tạo khung thông tin phòng
        form_section = ttk.LabelFrame(left_container, text="🛏️ THÔNG TIN PHÒNG", 
                                     style='Royal.TLabelframe', padding=15)
        form_section.pack(fill=tk.BOTH, expand=True)
        
        # Form content
        form_content = tk.Frame(form_section, bg=self.colors['white'])
        form_content.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Tạo khung nhập mã phòng
        ttk.Label(form_content, text="Mã phòng:", style='Royal.TLabel').grid(row=0, column=0, sticky='w', pady=10)
        self.ma_phong_entry = ttk.Entry(form_content, width=25, style='Royal.TEntry', font=self.font_normal)
        self.ma_phong_entry.grid(row=0, column=1, pady=10, padx=(10, 0))
        
        # Tạo combobox chọn loại phòng
        ttk.Label(form_content, text="Loại phòng:", style='Royal.TLabel').grid(row=1, column=0, sticky='w', pady=10)
        self.loai_phong_combobox = ttk.Combobox(form_content, width=22, style='Royal.TCombobox', font=self.font_normal)
        self.loai_phong_combobox.grid(row=1, column=1, pady=10, padx=(10, 0))
        
        # Tạo combobox chọn tình trạng
        ttk.Label(form_content, text="Tình trạng:", style='Royal.TLabel').grid(row=2, column=0, sticky='w', pady=10)
        self.tinh_trang_combobox = ttk.Combobox(form_content, width=22, 
                                               values=['Trống', 'Đã đặt', 'Bảo trì'],
                                               style='Royal.TCombobox', font=self.font_normal)
        self.tinh_trang_combobox.grid(row=2, column=1, pady=10, padx=(10, 0))
        
        # Tạo khung nhập giá phòng
        ttk.Label(form_content, text="Giá phòng (VNĐ):", style='Royal.TLabel').grid(row=3, column=0, sticky='w', pady=10)
        self.gia_phong_entry = ttk.Entry(form_content, width=25, style='Royal.TEntry', font=self.font_normal)
        self.gia_phong_entry.grid(row=3, column=1, pady=10, padx=(10, 0))
        
        # Tạo các nút chức năng
        button_frame = tk.Frame(form_content, bg=self.colors['white'])
        button_frame.grid(row=4, column=0, columnspan=2, pady=25)
        
        buttons = [
            ("➕ Thêm mới", self.them_phong, 'Teal.TButton'),
            ("💾 Lưu thông tin", self.luu_phong, 'Ocean.TButton'),
            ("✏️ Cập nhật", self.sua_phong, 'Gold.TButton'),
            ("❌ Hủy bỏ", self.huy_thaotac_phong, 'Danger.TButton'),
            ("🗑️ Xóa", self.xoa_phong, 'Danger.TButton'),
        ]
        
        for text, command, style in buttons:
            btn = ttk.Button(button_frame, text=text, command=command, style=style)
            btn.pack(side=tk.LEFT, padx=5, pady=5, fill=tk.X, expand=True)
        
        # Bên phải - Danh sách
        right_container = tk.Frame(content_frame, bg=self.colors['light_gray'])
        right_container.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Tạo khung danh sách phòng
        list_section = ttk.LabelFrame(right_container, text="📊 DANH SÁCH PHÒNG", 
                                     style='Royal.TLabelframe', padding=15)
        list_section.pack(fill=tk.BOTH, expand=True)
        
        # Treeview với scrollbar
        list_content = tk.Frame(list_section, bg=self.colors['white'])
        list_content.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Tạo Treeview hiển thị danh sách phòng
        columns = ("Mã Phòng", "Loại Phòng", "Tình trạng", "Giá phòng")
        self.tree_phong = ttk.Treeview(list_content, columns=columns, show="headings", 
                                      height=20, style='Royal.Treeview')
        
        # Định dạng cột
        column_widths = {"Mã Phòng": 120, "Loại Phòng": 200, "Tình trạng": 120, "Giá phòng": 150}
        
        for col in columns:
            self.tree_phong.heading(col, text=col, anchor='w')
            self.tree_phong.column(col, width=column_widths.get(col, 120), anchor='w')
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_content, orient=tk.VERTICAL, 
                                 command=self.tree_phong.yview)
        self.tree_phong.configure(yscrollcommand=scrollbar.set)
        
        # Layout
        self.tree_phong.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind sự kiện chọn dòng
        self.tree_phong.bind('<<TreeviewSelect>>', self.on_phong_select)
        
        # Tải dữ liệu
        self.load_phong()
        self.refresh_loaiphong_combobox()
        self.update_status("Đã tải xong dữ liệu phòng")
    
    def show_khachhang_module(self):
        """Hiển thị module khách hàng"""
        self.clear_main_content()
        self.current_module = "khachhang"
        self.update_module_label("Module: Quản lý khách hàng")
        self.update_status("Đang tải dữ liệu khách hàng...")
        
        # Container chính
        container = tk.Frame(self.main_content, bg=self.colors['light_gray'])
        container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Tiêu đề module
        title_frame = tk.Frame(container, bg=self.colors['light_gray'])
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = tk.Label(title_frame, 
                              text="👥 QUẢN LÝ KHÁCH HÀNG",
                              font=("Times New Roman", 18, "bold"),
                              bg=self.colors['light_gray'],
                              fg=self.colors['primary'])
        title_label.pack(side=tk.LEFT)
        
        # Nút quay lại
        back_button = tk.Button(title_frame, text="🔙 Quay lại",
                              command=self.show_welcome_screen,
                              font=("Times New Roman", 10),
                              bg=self.colors['medium_gray'],
                              fg=self.colors['text_dark'],
                              relief='flat',
                              cursor='hand2')
        back_button.pack(side=tk.RIGHT)
        
        # Container chia đôi
        content_frame = tk.Frame(container, bg=self.colors['light_gray'])
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Bên trái - Form nhập liệu
        left_container = tk.Frame(content_frame, bg=self.colors['light_gray'])
        left_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Tạo khung thông tin khách hàng
        form_section = ttk.LabelFrame(left_container, text="👥 THÔNG TIN KHÁCH HÀNG", 
                                     style='Royal.TLabelframe', padding=15)
        form_section.pack(fill=tk.BOTH, expand=True)
        
        # Form content
        form_content = tk.Frame(form_section, bg=self.colors['white'])
        form_content.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Tạo khung nhập mã khách hàng
        ttk.Label(form_content, text="Mã KH:", style='Royal.TLabel').grid(row=0, column=0, sticky='w', pady=10)
        self.ma_kh_entry = ttk.Entry(form_content, width=25, style='Royal.TEntry', font=self.font_normal)
        self.ma_kh_entry.grid(row=0, column=1, pady=10, padx=(10, 0))
        
        # Tạo khung nhập tên khách hàng
        ttk.Label(form_content, text="Tên KH:", style='Royal.TLabel').grid(row=1, column=0, sticky='w', pady=10)
        self.ten_kh_entry = ttk.Entry(form_content, width=25, style='Royal.TEntry', font=self.font_normal)
        self.ten_kh_entry.grid(row=1, column=1, pady=10, padx=(10, 0))
        
        # Tạo khung nhập CCCD
        ttk.Label(form_content, text="CCCD:", style='Royal.TLabel').grid(row=2, column=0, sticky='w', pady=10)
        self.cccd_entry = ttk.Entry(form_content, width=25, style='Royal.TEntry', font=self.font_normal)
        self.cccd_entry.grid(row=2, column=1, pady=10, padx=(10, 0))
        
        # Tạo khung nhập số điện thoại
        ttk.Label(form_content, text="SĐT:", style='Royal.TLabel').grid(row=3, column=0, sticky='w', pady=10)
        self.sdt_entry = ttk.Entry(form_content, width=25, style='Royal.TEntry', font=self.font_normal)
        self.sdt_entry.grid(row=3, column=1, pady=10, padx=(10, 0))
        
        # Tạo các nút chức năng
        button_frame = tk.Frame(form_content, bg=self.colors['white'])
        button_frame.grid(row=4, column=0, columnspan=2, pady=25)
        
        buttons = [
            ("➕ Thêm mới", self.them_khachhang, 'Teal.TButton'),
            ("💾 Lưu thông tin", self.luu_khachhang, 'Ocean.TButton'),
            ("✏️ Cập nhật", self.sua_khachhang, 'Gold.TButton'),
            ("❌ Hủy bỏ", self.huy_thaotac_khachhang, 'Danger.TButton'),
            ("🗑️ Xóa", self.xoa_khachhang, 'Danger.TButton'),
        ]
        
        for text, command, style in buttons:
            btn = ttk.Button(button_frame, text=text, command=command, style=style)
            btn.pack(side=tk.LEFT, padx=5, pady=5, fill=tk.X, expand=True)
        
        # Bên phải - Danh sách
        right_container = tk.Frame(content_frame, bg=self.colors['light_gray'])
        right_container.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Tạo khung danh sách khách hàng
        list_section = ttk.LabelFrame(right_container, text="📊 DANH SÁCH KHÁCH HÀNG", 
                                     style='Royal.TLabelframe', padding=15)
        list_section.pack(fill=tk.BOTH, expand=True)
        
        # Treeview với scrollbar
        list_content = tk.Frame(list_section, bg=self.colors['white'])
        list_content.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Tạo Treeview hiển thị danh sách khách hàng
        columns = ("Mã KH", "Tên KH", "CCCD", "SĐT")
        self.tree_khachhang = ttk.Treeview(list_content, columns=columns, show="headings", 
                                          height=20, style='Royal.Treeview')
        
        # Định dạng cột
        column_widths = {"Mã KH": 100, "Tên KH": 200, "CCCD": 150, "SĐT": 120}
        
        for col in columns:
            self.tree_khachhang.heading(col, text=col, anchor='w')
            self.tree_khachhang.column(col, width=column_widths.get(col, 120), anchor='w')
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_content, orient=tk.VERTICAL, 
                                 command=self.tree_khachhang.yview)
        self.tree_khachhang.configure(yscrollcommand=scrollbar.set)
        
        # Layout
        self.tree_khachhang.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind sự kiện chọn dòng
        self.tree_khachhang.bind('<<TreeviewSelect>>', self.on_khachhang_select)
        
        # Tải dữ liệu
        self.load_khachhang()
        self.update_status("Đã tải xong dữ liệu khách hàng")
    
    # ==================== CHỨC NĂNG HỆ THỐNG ====================
    
    def export_excel(self, table_name):
        """Xuất dữ liệu từ bảng ra file Excel"""
        try:
            # Hiển thị hộp thoại chọn nơi lưu file
            file_path = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
                initialfile=f"{table_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
            )
            
            if file_path:
                self.update_status(f"Đang xuất dữ liệu {table_name}...", "warning")
                
                # Xuất dữ liệu
                success, message = self.functions.export_to_excel(table_name, file_path)
                
                if success:
                    messagebox.showinfo("Thành công", message)
                    self.update_status(f"Đã xuất thành công {table_name}")
                else:
                    messagebox.showerror("Lỗi", message)
                    self.update_status(f"Lỗi xuất {table_name}", "error")
                    
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể xuất Excel: {str(e)}")
            self.update_status("Lỗi xuất Excel", "error")
    
    def export_all_excel(self):
        """Xuất tất cả các bảng ra file Excel riêng biệt"""
        try:
            # Hiển thị hộp thoại chọn thư mục
            folder_path = filedialog.askdirectory(title="Chọn thư mục lưu file Excel")
            
            if folder_path:
                self.update_status("Đang xuất tất cả dữ liệu...", "warning")
                
                tables = ['DATPHONG', 'NHANVIEN', 'PHONG', 'KHACHHANG']
                success_count = 0
                
                for table in tables:
                    file_path = os.path.join(folder_path, f"{table}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx")
                    success, message = self.functions.export_to_excel(table, file_path)
                    
                    if success:
                        success_count += 1
                
                if success_count == len(tables):
                    messagebox.showinfo("Thành công", f"Đã xuất thành công {success_count}/{len(tables)} file Excel!")
                    self.update_status(f"Đã xuất {success_count} file Excel")
                else:
                    messagebox.showwarning("Cảnh báo", f"Xuất được {success_count}/{len(tables)} file. Vui lòng kiểm tra lại!")
                    self.update_status(f"Xuất được {success_count}/{len(tables)} file", "warning")
                    
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể xuất tất cả Excel: {str(e)}")
            self.update_status("Lỗi xuất tất cả Excel", "error")
    
    def refresh_data(self):
        """Làm mới dữ liệu"""
        if self.current_module == "datphong":
            self.load_datphong()
            self.refresh_datphong_comboboxes()
            self.update_status("Đã làm mới dữ liệu đặt phòng")
        elif self.current_module == "nhanvien":
            self.load_nhanvien()
            self.refresh_chucvu_combobox()
            self.update_status("Đã làm mới dữ liệu nhân viên")
        elif self.current_module == "phong":
            self.load_phong()
            self.refresh_loaiphong_combobox()
            self.update_status("Đã làm mới dữ liệu phòng")
        elif self.current_module == "khachhang":
            self.load_khachhang()
            self.update_status("Đã làm mới dữ liệu khách hàng")
        else:
            messagebox.showinfo("Thông báo", "Vui lòng chọn một module để làm mới dữ liệu")
    
    def show_statistics(self):
        """Hiển thị thống kê hệ thống"""
        try:
            stats_window = tk.Toplevel(self.root)
            stats_window.title("📊 Thống kê hệ thống")
            stats_window.geometry("600x400")
            stats_window.configure(bg=self.colors['white'])
            
            # Tiêu đề
            title_label = tk.Label(stats_window, 
                                  text="📊 THỐNG KÊ HỆ THỐNG",
                                  font=("Times New Roman", 16, "bold"),
                                  bg=self.colors['white'],
                                  fg=self.colors['primary'])
            title_label.pack(pady=20)
            
            # Lấy dữ liệu thống kê
            stats_data = self.get_system_statistics()
            
            # Hiển thị thống kê
            stats_text = tk.Text(stats_window, height=15, width=70,
                                font=("Times New Roman", 11),
                                bg=self.colors['white'],
                                fg=self.colors['text_dark'])
            stats_text.pack(padx=20, pady=10)
            
            for stat in stats_data:
                stats_text.insert(tk.END, f"• {stat}\n")
            
            stats_text.config(state=tk.DISABLED)
            
            # Nút đóng
            close_button = tk.Button(stats_window, text="Đóng",
                                    command=stats_window.destroy,
                                    font=("Times New Roman", 11, "bold"),
                                    bg=self.colors['ocean_blue'],
                                    fg='white',
                                    padx=30,
                                    pady=8)
            close_button.pack(pady=10)
            
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể hiển thị thống kê: {str(e)}")
    
    def get_system_statistics(self):
        """Lấy thống kê hệ thống"""
        stats = []
        try:
            # Đếm số lượng đặt phòng
            self.db.execute_query("SELECT COUNT(*) FROM DATPHONG")
            stats.append(f"Số lượng đặt phòng: {self.db.cursor.fetchone()[0]}")
            
            # Đếm số lượng nhân viên
            self.db.execute_query("SELECT COUNT(*) FROM NHANVIEN")
            stats.append(f"Số lượng nhân viên: {self.db.cursor.fetchone()[0]}")
            
            # Đếm số lượng phòng
            self.db.execute_query("SELECT COUNT(*) FROM PHONG")
            stats.append(f"Tổng số phòng: {self.db.cursor.fetchone()[0]}")
            
            # Đếm phòng trống
            self.db.execute_query("SELECT COUNT(*) FROM PHONG WHERE TINHTRANG = 'Trống'")
            stats.append(f"Số phòng trống: {self.db.cursor.fetchone()[0]}")
            
            # Đếm phòng đã đặt
            self.db.execute_query("SELECT COUNT(*) FROM PHONG WHERE TINHTRANG = 'Đã đặt'")
            stats.append(f"Số phòng đã đặt: {self.db.cursor.fetchone()[0]}")
            
            # Đếm số lượng khách hàng
            self.db.execute_query("SELECT COUNT(*) FROM KHACHHANG")
            stats.append(f"Số lượng khách hàng: {self.db.cursor.fetchone()[0]}")
            
            # Tổng doanh thu từ đặt phòng (ước tính)
            self.db.execute_query("""
                SELECT SUM(p.GIAPHONG * (julianday(dp.NGAYDI) - julianday(dp.NGAYDEN)))
                FROM DATPHONG dp
                JOIN PHONG p ON dp.MAP = p.MAP
                WHERE dp.NGAYDEN IS NOT NULL AND dp.NGAYDI IS NOT NULL
            """)
            total_revenue = self.db.cursor.fetchone()[0] or 0
            stats.append(f"Tổng doanh thu ước tính: {int(total_revenue):,} VNĐ")
            
        except Exception as e:
            stats.append(f"Lỗi khi lấy thống kê: {str(e)}")
        
        return stats
    
    def show_about(self):
        """Hiển thị thông tin về ứng dụng"""
        messagebox.showinfo("Thông tin", 
                          """OCEAN VIEW - Hệ thống quản lý khách sạn 5 sao
                          
Phiên bản: 2.0
Ngày phát hành: 2024
Phát triển bởi: Ocean View Development Team
                          
© 2024 Ocean View Resort. All rights reserved.""")
    
    def show_help(self):
        """Hiển thị trợ giúp"""
        help_text = """HƯỚNG DẪN SỬ DỤNG HỆ THỐNG

🏨 QUẢN LÝ:
- Đặt phòng: Quản lý thông tin đặt phòng của khách
- Nhân viên: Quản lý thông tin nhân viên khách sạn
- Phòng: Quản lý thông tin phòng và tình trạng
- Khách hàng: Quản lý thông tin khách hàng

📊 XUẤT EXCEL:
- Xuất từng bảng dữ liệu ra file Excel riêng biệt
- Xuất tất cả: Xuất tất cả các bảng ra cùng một thư mục

⚙️ HỆ THỐNG:
- Làm mới dữ liệu: Tải lại dữ liệu từ database
- Thống kê: Xem thống kê tổng quan hệ thống
- Thông tin: Xem thông tin về ứng dụng
- Trợ giúp: Hiển thị hướng dẫn sử dụng

Mỗi module đều có các chức năng:
- Thêm mới: Thêm bản ghi mới
- Lưu thông tin: Lưu thông tin vào database
- Cập nhật: Cập nhật thông tin đã chọn
- Hủy bỏ: Xóa form nhập liệu
- Xóa: Xóa bản ghi đã chọn"""
        
        messagebox.showinfo("Trợ giúp", help_text)
    
    # ==================== CÁC CHỨC NĂNG XỬ LÝ DỮ LIỆU ====================
    # (Giữ nguyên tất cả các phương thức xử lý dữ liệu từ phiên bản trước)
    # Bao gồm: load_datphong, on_datphong_select, them_datphong, luu_datphong, 
    # sua_datphong, xoa_datphong, huy_thaotac_datphong, refresh_datphong_comboboxes,
    # load_nhanvien, on_nhanvien_select, them_nhanvien, luu_nhanvien, sua_nhanvien,
    # xoa_nhanvien, huy_thaotac_nhanvien, refresh_chucvu_combobox, load_phong,
    # on_phong_select, them_phong, luu_phong, sua_phong, xoa_phong, huy_thaotac_phong,
    # refresh_loaiphong_combobox, load_khachhang, on_khachhang_select, them_khachhang,
    # luu_khachhang, sua_khachhang, xoa_khachhang, huy_thaotac_khachhang
    
    # ==================== CÁC PHƯƠNG THỨC XỬ LÝ DỮ LIỆU ====================
    
    def load_datphong(self):
        """Tải danh sách đặt phòng lên treeview"""
        try:
            # Xóa dữ liệu cũ
            for item in self.tree_datphong.get_children():
                self.tree_datphong.delete(item)
            
            # Tải dữ liệu mới (đã được xử lý ngày tháng trong hàm load_datphong)
            data = self.functions.load_datphong()
            for row in data:
                self.tree_datphong.insert("", tk.END, values=row)
                
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể tải danh sách đặt phòng: {str(e)}")
    
    def on_datphong_select(self, event):
        """Xử lý sự kiện khi chọn đặt phòng từ danh sách"""
        try:
            selected_item = self.tree_datphong.selection()
            if selected_item:
                item = self.tree_datphong.item(selected_item[0])
                values = item['values']
                
                # Lưu mã phòng cũ
                self.old_maphong = values[3]
                
                # Điền dữ liệu vào form
                self.ma_dp_entry.delete(0, tk.END)
                self.ma_dp_entry.insert(0, values[0])
                
                # Tìm và chọn khách hàng
                ma_kh = values[1]
                for item_text in self.ma_kh_combobox['values']:
                    if item_text.startswith(ma_kh):
                        self.ma_kh_combobox.set(item_text)
                        break
                
                # Tìm và chọn phòng
                ma_phong = values[3]
                for item_text in self.ma_phong_combobox['values']:
                    if item_text.startswith(ma_phong):
                        self.ma_phong_combobox.set(item_text)
                        break
                
                # Tìm và chọn nhân viên
                ma_nv = values[5]
                for item_text in self.ma_nv_combobox['values']:
                    if item_text.startswith(ma_nv):
                        self.ma_nv_combobox.set(item_text)
                        break
                
                # Điền ngày đến, ngày đi (đã được định dạng trong hàm load_datphong)
                self.ngay_den_entry.delete(0, tk.END)
                self.ngay_di_entry.delete(0, tk.END)
                
                # Chuyển đổi ngày từ định dạng hiển thị sang định dạng database
                ngay_den_display = values[6]  # Định dạng dd/mm/yyyy
                ngay_di_display = values[7]   # Định dạng dd/mm/yyyy
                
                if ngay_den_display:
                    try:
                        # Chuyển từ dd/mm/yyyy sang yyyy-mm-dd
                        ngay_den_db = datetime.strptime(ngay_den_display, "%d/%m/%Y").strftime("%Y-%m-%d")
                        self.ngay_den_entry.insert(0, ngay_den_db)
                    except:
                        self.ngay_den_entry.insert(0, ngay_den_display)
                
                if ngay_di_display:
                    try:
                        ngay_di_db = datetime.strptime(ngay_di_display, "%d/%m/%Y").strftime("%Y-%m-%d")
                        self.ngay_di_entry.insert(0, ngay_di_db)
                    except:
                        self.ngay_di_entry.insert(0, ngay_di_display)
        except Exception as e:
            print(f"Lỗi khi chọn đặt phòng: {e}")
    
    def them_datphong(self):
        """Xử lý chức năng thêm đặt phòng"""
        self.huy_thaotac_datphong()
        self.ma_dp_entry.focus()
    
    def luu_datphong(self):
        """Xử lý chức năng lưu đặt phòng"""
        try:
            # Lấy dữ liệu từ form
            madp = self.ma_dp_entry.get().strip()
            makh = self.ma_kh_combobox.get().split(' - ')[0] if self.ma_kh_combobox.get() else ""
            maphong = self.ma_phong_combobox.get().split(' - ')[0] if self.ma_phong_combobox.get() else ""
            manv = self.ma_nv_combobox.get().split(' - ')[0] if self.ma_nv_combobox.get() else ""
            ngayden = self.ngay_den_entry.get().strip()
            ngaydi = self.ngay_di_entry.get().strip()
            
            # Validate dữ liệu
            if not all([madp, makh, maphong, manv, ngayden, ngaydi]):
                messagebox.showwarning("Cảnh báo", "Vui lòng điền đầy đủ thông tin!")
                return
            
            # Kiểm tra định dạng ngày
            try:
                datetime.strptime(ngayden, "%Y-%m-%d")
                datetime.strptime(ngaydi, "%Y-%m-%d")
            except ValueError:
                messagebox.showerror("Lỗi", "Định dạng ngày không hợp lệ! Vui lòng sử dụng định dạng yyyy-mm-dd")
                return
            
            # Kiểm tra xem là thêm mới hay cập nhật
            self.db.execute_query("SELECT COUNT(*) FROM DATPHONG WHERE MADP = ?", (madp,))
            datphong_exists = self.db.cursor.fetchone()[0] > 0
            
            if datphong_exists:
                # Cập nhật đặt phòng
                success, message = self.functions.sua_datphong(madp, makh, maphong, manv, ngayden, ngaydi, self.old_maphong)
            else:
                # Thêm đặt phòng mới
                success, message = self.functions.them_datphong(madp, makh, maphong, manv, ngayden, ngaydi)
            
            if success:
                messagebox.showinfo("Thành công", message)
                self.load_datphong()
                self.refresh_datphong_comboboxes()
                self.huy_thaotac_datphong()
                self.update_status("Đã lưu đặt phòng thành công")
            else:
                messagebox.showerror("Lỗi", message)
                self.update_status("Lỗi khi lưu đặt phòng", "error")
            
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể lưu thông tin: {str(e)}")
            self.update_status("Lỗi khi lưu thông tin", "error")
    
    def sua_datphong(self):
        """Xử lý chức năng sửa đặt phòng"""
        if not self.tree_datphong.selection():
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn đặt phòng cần sửa!")
            return
        self.luu_datphong()
    
    def xoa_datphong(self):
        """Xử lý chức năng xóa đặt phòng"""
        selected_item = self.tree_datphong.selection()
        if not selected_item:
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn đặt phòng cần xóa!")
            return
        
        if messagebox.askyesno("Xác nhận", "Bạn có chắc chắn muốn xóa đặt phòng này?"):
            try:
                madp = self.ma_dp_entry.get().strip()
                maphong = self.ma_phong_combobox.get().split(' - ')[0] if self.ma_phong_combobox.get() else ""
                
                success, message = self.functions.xoa_datphong(madp, maphong)
                
                if success:
                    messagebox.showinfo("Thành công", message)
                    self.huy_thaotac_datphong()
                    self.load_datphong()
                    self.refresh_datphong_comboboxes()
                    self.update_status("Đã xóa đặt phòng thành công")
                else:
                    messagebox.showerror("Lỗi", message)
                    self.update_status("Lỗi khi xóa đặt phòng", "error")
                    
            except Exception as e:
                messagebox.showerror("Lỗi", f"Không thể xóa đặt phòng: {str(e)}")
                self.update_status("Lỗi khi xóa đặt phòng", "error")
    
    def huy_thaotac_datphong(self):
        """Xử lý chức năng hủy bỏ thao tác đặt phòng"""
        self.ma_dp_entry.delete(0, tk.END)
        self.ma_kh_combobox.set('')
        self.ma_phong_combobox.set('')
        self.ma_nv_combobox.set('')
        self.ngay_den_entry.delete(0, tk.END)
        self.ngay_den_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.ngay_di_entry.delete(0, tk.END)
        self.ngay_di_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.old_maphong = None
    
    def refresh_datphong_comboboxes(self):
        """Làm mới combobox cho tab đặt phòng"""
        # Tải danh sách khách hàng
        makh_list = self.functions.load_makh()
        self.ma_kh_combobox['values'] = [f"{row[0]} - {row[1]}" for row in makh_list]
        
        # Tải danh sách phòng trống
        maphong_list = self.functions.load_maphong()
        self.ma_phong_combobox['values'] = [f"{row[0]} - {row[1]}" for row in maphong_list]
        
        # Tải danh sách nhân viên
        manv_list = self.functions.load_manv()
        self.ma_nv_combobox['values'] = [f"{row[0]} - {row[1]}" for row in manv_list]
    
    def load_nhanvien(self):
        """Tải danh sách nhân viên lên treeview"""
        try:
            # Xóa dữ liệu cũ
            for item in self.tree_nhanvien.get_children():
                self.tree_nhanvien.delete(item)
            
            # Tải dữ liệu mới (đã được định dạng trong hàm load_nhanvien)
            data = self.functions.load_nhanvien()
            for row in data:
                self.tree_nhanvien.insert("", tk.END, values=row)
                
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể tải danh sách nhân viên: {str(e)}")
    
    def on_nhanvien_select(self, event):
        """Xử lý sự kiện khi chọn nhân viên từ danh sách"""
        try:
            selected_item = self.tree_nhanvien.selection()
            if selected_item:
                item = self.tree_nhanvien.item(selected_item[0])
                values = item['values']
                
                # Điền dữ liệu vào form
                self.ma_nv_entry.delete(0, tk.END)
                self.ma_nv_entry.insert(0, values[0])
                self.ten_nv_entry.delete(0, tk.END)
                self.ten_nv_entry.insert(0, values[1])
                self.gioi_tinh_combobox.set(values[2])
                self.nam_sinh_entry.delete(0, tk.END)
                self.nam_sinh_entry.insert(0, values[3])
                self.chuc_vu_combobox.set(values[4])
                self.luong_entry.delete(0, tk.END)
                # Xóa dấu phân cách hàng nghìn trước khi hiển thị
                luong_value = values[5].replace('.', '') if values[5] else '0'
                self.luong_entry.insert(0, luong_value)
        except Exception as e:
            print(f"Lỗi khi chọn nhân viên: {e}")
    
    def them_nhanvien(self):
        """Xử lý chức năng thêm nhân viên"""
        self.huy_thaotac_nhanvien()
        self.ma_nv_entry.focus()
    
    def luu_nhanvien(self):
        """Xử lý chức năng lưu nhân viên"""
        try:
            # Lấy dữ liệu từ form
            manv = self.ma_nv_entry.get().strip()
            tennv = self.ten_nv_entry.get().strip()
            gioitinh = self.gioi_tinh_combobox.get().strip()
            namsinh = self.nam_sinh_entry.get().strip()
            chucvu = self.chuc_vu_combobox.get().strip()
            luong = self.luong_entry.get().strip()
            
            # Validate dữ liệu
            if not all([manv, tennv, gioitinh, namsinh, chucvu, luong]):
                messagebox.showwarning("Cảnh báo", "Vui lòng điền đầy đủ thông tin!")
                return
            
            # Xóa dấu phân cách hàng nghìn nếu có
            luong = luong.replace('.', '').replace(',', '')
            
            # Kiểm tra xem là thêm mới hay cập nhật
            self.db.execute_query("SELECT COUNT(*) FROM NHANVIEN WHERE MANV = ?", (manv,))
            nhanvien_exists = self.db.cursor.fetchone()[0] > 0
            
            if nhanvien_exists:
                # Cập nhật nhân viên
                success, message = self.functions.sua_nhanvien(manv, tennv, gioitinh, namsinh, chucvu, luong)
            else:
                # Thêm nhân viên mới
                success, message = self.functions.them_nhanvien(manv, tennv, gioitinh, namsinh, chucvu, luong)
            
            if success:
                messagebox.showinfo("Thành công", message)
                self.load_nhanvien()
                self.refresh_chucvu_combobox()
                self.huy_thaotac_nhanvien()
                self.update_status("Đã lưu nhân viên thành công")
            else:
                messagebox.showerror("Lỗi", message)
                self.update_status("Lỗi khi lưu nhân viên", "error")
            
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể lưu thông tin: {str(e)}")
            self.update_status("Lỗi khi lưu thông tin", "error")
    
    def sua_nhanvien(self):
        """Xử lý chức năng sửa nhân viên"""
        if not self.tree_nhanvien.selection():
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn nhân viên cần sửa!")
            return
        self.luu_nhanvien()
    
    def xoa_nhanvien(self):
        """Xử lý chức năng xóa nhân viên"""
        selected_item = self.tree_nhanvien.selection()
        if not selected_item:
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn nhân viên cần xóa!")
            return
        
        if messagebox.askyesno("Xác nhận", "Bạn có chắc chắn muốn xóa nhân viên này?"):
            try:
                manv = self.ma_nv_entry.get().strip()
                success, message = self.functions.xoa_nhanvien(manv)
                
                if success:
                    messagebox.showinfo("Thành công", message)
                    self.huy_thaotac_nhanvien()
                    self.load_nhanvien()
                    self.refresh_chucvu_combobox()
                    self.update_status("Đã xóa nhân viên thành công")
                else:
                    messagebox.showerror("Lỗi", message)
                    self.update_status("Lỗi khi xóa nhân viên", "error")
                    
            except Exception as e:
                messagebox.showerror("Lỗi", f"Không thể xóa nhân viên: {str(e)}")
                self.update_status("Lỗi khi xóa nhân viên", "error")
    
    def huy_thaotac_nhanvien(self):
        """Xử lý chức năng hủy bỏ thao tác nhân viên"""
        self.ma_nv_entry.delete(0, tk.END)
        self.ten_nv_entry.delete(0, tk.END)
        self.gioi_tinh_combobox.set('')
        self.nam_sinh_entry.delete(0, tk.END)
        self.chuc_vu_combobox.set('')
        self.luong_entry.delete(0, tk.END)
    
    def refresh_chucvu_combobox(self):
        """Làm mới combobox chức vụ"""
        chucvu_list = self.functions.load_chucvu()
        self.chuc_vu_combobox['values'] = chucvu_list
    
    def load_phong(self):
        """Tải danh sách phòng lên treeview"""
        try:
            # Xóa dữ liệu cũ
            for item in self.tree_phong.get_children():
                self.tree_phong.delete(item)
            
            # Tải dữ liệu mới (đã được định dạng trong hàm load_phong)
            data = self.functions.load_phong()
            for row in data:
                self.tree_phong.insert("", tk.END, values=row)
                
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể tải danh sách phòng: {str(e)}")
    
    def on_phong_select(self, event):
        """Xử lý sự kiện khi chọn phòng từ danh sách"""
        try:
            selected_item = self.tree_phong.selection()
            if selected_item:
                item = self.tree_phong.item(selected_item[0])
                values = item['values']
                
                # Điền dữ liệu vào form
                self.ma_phong_entry.delete(0, tk.END)
                self.ma_phong_entry.insert(0, values[0])
                self.loai_phong_combobox.set(values[1])
                self.tinh_trang_combobox.set(values[2])
                self.gia_phong_entry.delete(0, tk.END)
                # Xóa dấu phân cách hàng nghìn trước khi hiển thị
                giaphong_value = values[3].replace('.', '') if values[3] else '0'
                self.gia_phong_entry.insert(0, giaphong_value)
        except Exception as e:
            print(f"Lỗi khi chọn phòng: {e}")
    
    def them_phong(self):
        """Xử lý chức năng thêm phòng"""
        self.huy_thaotac_phong()
        self.ma_phong_entry.focus()
    
    def luu_phong(self):
        """Xử lý chức năng lưu phòng"""
        try:
            # Lấy dữ liệu từ form
            maphong = self.ma_phong_entry.get().strip()
            loaiphong = self.loai_phong_combobox.get().strip()
            tinhtrang = self.tinh_trang_combobox.get().strip()
            giaphong = self.gia_phong_entry.get().strip()
            
            # Validate dữ liệu
            if not all([maphong, loaiphong, tinhtrang, giaphong]):
                messagebox.showwarning("Cảnh báo", "Vui lòng điền đầy đủ thông tin!")
                return
            
            # Xóa dấu phân cách hàng nghìn nếu có
            giaphong = giaphong.replace('.', '').replace(',', '')
            
            # Kiểm tra xem là thêm mới hay cập nhật
            self.db.execute_query("SELECT COUNT(*) FROM PHONG WHERE MAP = ?", (maphong,))
            phong_exists = self.db.cursor.fetchone()[0] > 0
            
            if phong_exists:
                # Cập nhật phòng
                success, message = self.functions.sua_phong(maphong, loaiphong, tinhtrang, giaphong)
            else:
                # Thêm phòng mới
                success, message = self.functions.them_phong(maphong, loaiphong, tinhtrang, giaphong)
            
            if success:
                messagebox.showinfo("Thành công", message)
                self.load_phong()
                self.refresh_loaiphong_combobox()
                self.huy_thaotac_phong()
                self.update_status("Đã lưu phòng thành công")
            else:
                messagebox.showerror("Lỗi", message)
                self.update_status("Lỗi khi lưu phòng", "error")
            
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể lưu thông tin: {str(e)}")
            self.update_status("Lỗi khi lưu thông tin", "error")
    
    def sua_phong(self):
        """Xử lý chức năng sửa phòng"""
        if not self.tree_phong.selection():
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn phòng cần sửa!")
            return
        self.luu_phong()
    
    def xoa_phong(self):
        """Xử lý chức năng xóa phòng"""
        selected_item = self.tree_phong.selection()
        if not selected_item:
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn phòng cần xóa!")
            return
        
        if messagebox.askyesno("Xác nhận", "Bạn có chắc chắn muốn xóa phòng này?"):
            try:
                maphong = self.ma_phong_entry.get().strip()
                success, message = self.functions.xoa_phong(maphong)
                
                if success:
                    messagebox.showinfo("Thành công", message)
                    self.huy_thaotac_phong()
                    self.load_phong()
                    self.refresh_loaiphong_combobox()
                    self.update_status("Đã xóa phòng thành công")
                else:
                    messagebox.showerror("Lỗi", message)
                    self.update_status("Lỗi khi xóa phòng", "error")
                    
            except Exception as e:
                messagebox.showerror("Lỗi", f"Không thể xóa phòng: {str(e)}")
                self.update_status("Lỗi khi xóa phòng", "error")
    
    def huy_thaotac_phong(self):
        """Xử lý chức năng hủy bỏ thao tác phòng"""
        self.ma_phong_entry.delete(0, tk.END)
        self.loai_phong_combobox.set('')
        self.tinh_trang_combobox.set('')
        self.gia_phong_entry.delete(0, tk.END)
    
    def refresh_loaiphong_combobox(self):
        """Làm mới combobox loại phòng"""
        loaiphong_list = self.functions.load_loaiphong()
        self.loai_phong_combobox['values'] = loaiphong_list
    
    def load_khachhang(self):
        """Tải danh sách khách hàng lên treeview"""
        try:
            # Xóa dữ liệu cũ
            for item in self.tree_khachhang.get_children():
                self.tree_khachhang.delete(item)
            
            # Tải dữ liệu mới
            data = self.functions.load_khachhang()
            for row in data:
                self.tree_khachhang.insert("", tk.END, values=row)
                
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể tải danh sách khách hàng: {str(e)}")
    
    def on_khachhang_select(self, event):
        """Xử lý sự kiện khi chọn khách hàng từ danh sách"""
        try:
            selected_item = self.tree_khachhang.selection()
            if selected_item:
                item = self.tree_khachhang.item(selected_item[0])
                values = item['values']
                
                # Điền dữ liệu vào form
                self.ma_kh_entry.delete(0, tk.END)
                self.ma_kh_entry.insert(0, values[0])
                self.ten_kh_entry.delete(0, tk.END)
                self.ten_kh_entry.insert(0, values[1])
                self.cccd_entry.delete(0, tk.END)
                self.cccd_entry.insert(0, values[2])
                self.sdt_entry.delete(0, tk.END)
                self.sdt_entry.insert(0, values[3])
        except Exception as e:
            print(f"Lỗi khi chọn khách hàng: {e}")
    
    def them_khachhang(self):
        """Xử lý chức năng thêm khách hàng"""
        self.huy_thaotac_khachhang()
        self.ma_kh_entry.focus()
    
    def luu_khachhang(self):
        """Xử lý chức năng lưu khách hàng"""
        try:
            # Lấy dữ liệu từ form
            makh = self.ma_kh_entry.get().strip()
            tenkh = self.ten_kh_entry.get().strip()
            cccd = self.cccd_entry.get().strip()
            sdt = self.sdt_entry.get().strip()
            
            # Validate dữ liệu
            if not all([makh, tenkh, cccd, sdt]):
                messagebox.showwarning("Cảnh báo", "Vui lòng điền đầy đủ thông tin!")
                return
            
            # Kiểm tra xem là thêm mới hay cập nhật
            self.db.execute_query("SELECT COUNT(*) FROM KHACHHANG WHERE MAKH = ?", (makh,))
            khachhang_exists = self.db.cursor.fetchone()[0] > 0
            
            if khachhang_exists:
                # Cập nhật khách hàng
                success, message = self.functions.sua_khachhang(makh, tenkh, cccd, sdt)
            else:
                # Thêm khách hàng mới
                success, message = self.functions.them_khachhang(makh, tenkh, cccd, sdt)
            
            if success:
                messagebox.showinfo("Thành công", message)
                self.load_khachhang()
                self.huy_thaotac_khachhang()
                self.update_status("Đã lưu khách hàng thành công")
            else:
                messagebox.showerror("Lỗi", message)
                self.update_status("Lỗi khi lưu khách hàng", "error")
            
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể lưu thông tin: {str(e)}")
            self.update_status("Lỗi khi lưu thông tin", "error")
    
    def sua_khachhang(self):
        """Xử lý chức năng sửa khách hàng"""
        if not self.tree_khachhang.selection():
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn khách hàng cần sửa!")
            return
        self.luu_khachhang()
    
    def xoa_khachhang(self):
        """Xử lý chức năng xóa khách hàng"""
        selected_item = self.tree_khachhang.selection()
        if not selected_item:
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn khách hàng cần xóa!")
            return
        
        if messagebox.askyesno("Xác nhận", "Bạn có chắc chắn muốn xóa khách hàng này?"):
            try:
                makh = self.ma_kh_entry.get().strip()
                success, message = self.functions.xoa_khachhang(makh)
                
                if success:
                    messagebox.showinfo("Thành công", message)
                    self.huy_thaotac_khachhang()
                    self.load_khachhang()
                    self.update_status("Đã xóa khách hàng thành công")
                else:
                    messagebox.showerror("Lỗi", message)
                    self.update_status("Lỗi khi xóa khách hàng", "error")
                    
            except Exception as e:
                messagebox.showerror("Lỗi", f"Không thể xóa khách hàng: {str(e)}")
                self.update_status("Lỗi khi xóa khách hàng", "error")
    
    def huy_thaotac_khachhang(self):
        """Xử lý chức năng hủy bỏ thao tác khách hàng"""
        self.ma_kh_entry.delete(0, tk.END)
        self.ten_kh_entry.delete(0, tk.END)
        self.cccd_entry.delete(0, tk.END)
        self.sdt_entry.delete(0, tk.END)


# ======================================================================
# =========================== CHẠY ỨNG DỤNG ============================
# ======================================================================

def main():
    """Hàm chính khởi chạy ứng dụng"""
    try:
        root = tk.Tk()
        app = HotelManagementApp(root)
        root.mainloop()
    except Exception as e:
        print(f"Lỗi chương trình: {e}")
        input("Nhấn Enter để thoát...")

if __name__ == "__main__":
    main()