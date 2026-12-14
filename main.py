def find_max(xs):
    # 空のリストの場合は例外を発生させる
    if not xs:
        raise ValueError("リストが空です")

    # 先頭の要素を最大値の初期値とする
    result = xs[0]

    # 2番目以降の要素と比較する
    for i in range(1, len(xs)):
        if xs[i] > result:
            result = xs[i]

    return result
