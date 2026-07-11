class Player():
    def __init__(self, id, name, speed_score, technique_score, goal_score, average_score, performance_type):
        self.id = id
        self.name = name
        self.speed_score = speed_score
        self.technique_score = technique_score
        self.goal_score = goal_score
        self.average_score = average_score
        self.performance_type = performance_type
    
    def calculate_average(self):
        average_score = self.speed_score * 30/100 + self.technique_score * 40/100 + self.goal_score * 30/100
        return average_score
    
    def classify_performance(self):
        if self.average_score < 5.0:
            print(self.performance_type, 'Dự bị yếu')
        elif self.average_score < 6.5:
            print(self.performance_type, 'Trung bình')
        elif self.average_score < 8.0:
            print(self.performance_type, 'Tốt')
        else:
            print(self.performance_type, 'Ngôi sao')

class PlayerManager:
    def __init__(self):
        self.players = []

    def add_player(self):
        id = input("Nhập mã cầu thủ mới: ")
        name = input("Nhập tên cầu thủ mới: ")
        speed_score = float("Nhập điểm tốc độ mới: ")
        technique_score = float("Nhập điểm kỹ thuật mới: ")
        goal_score = float("Nhập điểm ghi bàn mới: ")
        player = Player(id, name, speed_score, technique_score, goal_score)
        player.calculate_average
        player.classify_performance
        self.players.append(player)

    def show_all(self):
        for p in self.player:
            self.players.append({p.id, p.name, p.speed_score, p.technique_score, p.goal_score, p.average_score, p.performance_type})

    def update_player(self):
        id_player = input("Nhập mã cầu thủ cần cập nhật: ")
        for p in self.player:
            if p.id == id_player:
                pass

def main():
    while True:
        choise = input('''
======================= MENU =======================
1. Hiển thị danh sách cầu thủ
2. Thêm cầu thủ mới
3. Cập nhật thông tin cầu thủ
4. Xóa cầu thủ
5. Tìm kiếm cầu thủ
6. Thoát
====================================================
Nhập lựa chọn của bạn: ''')
        match choise:
            case '1':
                main.show_all
            case '2':
                main.add_player
            case '3':
                main.update_player
            case '4':
                pass
            case '5':
                pass
            case '6':
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý cầu thủ bóng đá!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")