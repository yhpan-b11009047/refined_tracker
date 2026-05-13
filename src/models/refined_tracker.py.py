import os
import json

class Tracker:
    def __init__(self, file_path):
        self.file_path = file_path
        self.data_list = self.load_data()

    def load_data(self):
        """從 JSON 檔案載入資料。"""
        if os.path.exists(self.file_path):
            try:
                with open(self.file_path, 'r', encoding='utf-8') as file:
                    return json.load(file)
            except (FileNotFoundError, json.JSONDecodeError):
                print(f"錯誤：無法從 {self.file_path} 載入資料，將使用空的資料清單。")
        return []

    def save_data(self):
        """將資料儲存到 JSON 檔案。"""
        try:
            with open(self.file_path, 'w', encoding='utf-8') as file:
                json.dump(self.data_list, file, ensure_ascii=False, indent=4)
        except IOError as e:
            print(f"錯誤：儲存資料時發生問題：{e}")

    def add_entry(self, entry):
        """新增一筆資料到清單中。"""
        if self.validate_entry(entry):
            self.data_list.append(entry)
            print("成功新增一筆資料。")
        else:
            print("錯誤：資料格式無效，必須包含 'name'、'amount' 和 'category' 欄位。")

    def validate_entry(self, entry):
        """驗證資料格式是否正確。"""
        if not isinstance(entry, dict):
            return False
        required_keys = ['name', 'amount', 'category']
        return all(key in entry for key in required_keys) and isinstance(entry['amount'], (int, float))

    def show_entries(self):
        """以可讀格式顯示所有資料。"""
        if self.data_list:
            print(json.dumps(self.data_list, indent=4, ensure_ascii=False))
        else:
            print("目前沒有任何資料。")

    def calculate_totals(self):
        """計算總金額與各分類的金額總計。"""
        total = sum(item['amount'] for item in self.data_list)
        category_totals = {}
        for item in self.data_list:
            category = item['category']
            category_totals[category] = category_totals.get(category, 0) + item['amount']
        return total, category_totals

    def clear_all(self):
        """清空所有資料並刪除檔案。"""
        self.data_list = []
        if os.path.exists(self.file_path):
            os.remove(self.file_path)
        print("所有資料已清空。")

def main():
    FILENAME = "records.json"
    tracker = Tracker(FILENAME)
    print("歡迎使用 Refined Tracker v1.0")

    while True:
        cmd = input("> ").strip().lower()
        if cmd == "exit":
            tracker.save_data()
            total, category_totals = tracker.calculate_totals()
            print(f"總花費金額：{total}")
            print(f"各分類金額總計：{category_totals}")
            break
        elif cmd.startswith("add "):
            try:
                raw_data = cmd[4:]
                entry = json.loads(raw_data)
                tracker.add_entry(entry)
            except json.JSONDecodeError:
                print("錯誤：無效的 JSON 格式，請輸入正確的 JSON 字串。")
        elif cmd == "show":
            tracker.show_entries()
        elif cmd == "clear_all":
            tracker.clear_all()
        else:
            print("未知指令。可用指令：add、show、exit、clear_all")

if __name__ == "__main__":
    main()  