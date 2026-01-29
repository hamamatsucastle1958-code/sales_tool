# 売上データをCSVから読み込んで集計するプログラム

prices = [] # 売上金額を入れるリスト

with open("sales.csv") as file:  # このブロックの中だけファイルを使い自動で閉じる
    lines = file.readlines()     # CSVを1行ずつ読み込む

    for line in lines[1:]:              # CSVのリストの2行目以降を1行ずつ処理する
        data = line.strip().split(",")  # 行の前後にある余分な改行や空白を消す,カンマで分割
        price = int(data[1])            # 文字列を数値に変換
        prices.append(price)            # 取り出した売上金額をリストに追加

total = sum(prices)             # 合計
average = total / len(prices)   # 平均
max_price = max(prices)         # 最大値

print("売上合計:", total)
print("売上平均:", average)
print("最大売上:", max_price)

