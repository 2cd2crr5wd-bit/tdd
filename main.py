def find_max(xs):
    # 空のリストの場合は例外を発生させる
    if len(xs) == 0:
        raise ValueError("リストが空です")

    # 先頭の要素を最大値の初期値とする
    result = xs[0]

    # 各要素を比較して最大値を更新する
    for x in xs:
        if x > result:
            result = x

    return result
