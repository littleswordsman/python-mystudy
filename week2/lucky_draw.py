import random

# 初始名单
lucky_list = ['tom', 'jary', 'mark', 'jan', 'andi']

# 每个奖项的配额（只能抽一次）
awards_left = {'一等': 1, '二等': 2, '三等': 3}


def draw_winners(name_list, count):
    winners = random.sample(name_list, count)
    for w in winners:
        name_list.remove(w)
    return winners

def show_remaining(name_list):
    if not name_list:
        print('名单已空')
    else:
        print('剩余名单:', "," .join(name_list))

def do_draw(prize_name, prize_count, name_list, awards):
    """
    处理一次抽奖：
    - 检查奖项是否已抽过
    - 检查剩余人数是否够
    - 执行抽取并打印结果
    """
    # 1. 检查这个奖项还能不能抽
    if awards[prize_name] == 0:
        print(f"「{prize_name}」已经抽过了！")
        return

    # 2. 检查人数够不够
    if prize_count > len(name_list):
        print(f"剩余 {len(name_list)} 人，不够抽 {prize_count} 人")
        return

    # 3. 抽！
    winners = draw_winners(name_list, prize_count)
    awards[prize_name] = 0   # 标记为已抽
    print(f"🎉 {prize_name}：{'、'.join(winners)}")


def main():
    while True:
        print("\n" + "=" * 30)
        print("1. 抽一等奖（1人）")
        print("2. 抽二等奖（2人）")
        print("3. 抽三等奖（3人）")
        print("list. 查看剩余名单")
        print("0. 退出")
        choice = input("请选择: ").strip()

        if choice == '1':
            do_draw('一等', 1, lucky_list, awards_left)
        elif choice == '2':
            do_draw('二等', 2, lucky_list, awards_left)
        elif choice == '3':
            do_draw('三等', 3, lucky_list, awards_left)
        elif choice.lower() == 'list':
            show_remaining(lucky_list)
        elif choice == '0':
            print("再见！")
            break
        else:
            print("无效输入，请重新选择")


if __name__ == "__main__":
    main()
        



