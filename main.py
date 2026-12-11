from pathlib import Path
from datetime import date

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "数据"
CONFIG_PATH = DATA_DIR / "配置.txt"
RECORD_PATH = DATA_DIR / "记录.txt"
REPORT_DIR = BASE_DIR / "报告"

def read_goal():
    DATA_DIR.mkdir(parents=True,exist_ok=True)
    if not CONFIG_PATH.exists():
        with CONFIG_PATH.open("w",encoding="utf-8") as f:
            f.write("60\n")
    with CONFIG_PATH.open("r",encoding="utf-8") as f:
        goal = f.read().strip()
    return int(goal)


def add_record(subject,minutes):
    DATA_DIR.mkdir(parents=True,exist_ok=True)
    with open(RECORD_PATH,"a",encoding="utf-8") as f:
         f.write(f"{date.today().isoformat()},{subject},{int(minutes)}\n")


def read_records():
    records = []
    if not RECORD_PATH.exists():
        return []
    with RECORD_PATH.open("r",encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(",")
            if len(parts) != 3:
                continue
            record = {"date": parts[0],"subject":parts[1],"minutes":int(parts[2])}
            records.append(record)
    return records


def show_records(records):
    if not records:
        print("暂无记录")
        return
    number = 0
    for record in records:
        number += 1
        print(f"{number}. 日期：{record["date"]}, 科目:{record["subject"]},时间：{int(record["minutes"])}分钟")


def show_stats(records,goal):
    days = set()
    per_day = {}
    per_subject = {}
    total_min = 0
    date_pass = 0
    for record in records:
        days.add(record["date"])
        d = record["date"]
        s = record["subject"]
        if d not in per_day:
            per_day[d] = record["minutes"]
        else:
            per_day[d] += record["minutes"]
        if s not in per_subject:
            per_subject[s] = record["minutes"]
        else:
            per_subject[s] += record["minutes"]
        total_min += record["minutes"]
    for d in per_day:
        if per_day[d] >= goal:
            date_pass += 1
    if len(days) == 0:
        average_per_day = 0
    else:
        average_per_day = total_min / len(days)
    print(f"总共学习天数：{len(days)}天\n",f"打卡次数：{len(records)}次\n",f"总共学习时间：{total_min}分钟\n",f"平均每天学习时间：{average_per_day:.2f}分钟\n",f"达标天数：{date_pass}天\n",f"科目汇总:{per_subject}\n")


def save_report(records,goal):
    REPORT_DIR.mkdir(parents=True,exist_ok=True)
    REPORT_PATH = REPORT_DIR / f"报告-{date.today().isoformat()}.txt"
    if not records:
        with REPORT_PATH.open("w",encoding="utf-8") as f:
           f.write(f"暂无记录\n")
        return 
    total_minutes = sum(record["minutes"] for record in records)
    pass_days = 0
    per_day = {}
    per_subject = {}
    for r in records:
        if r["date"] not in per_day:
            per_day[r["date"]] = r["minutes"]
        else:
            per_day[r["date"]] += r["minutes"]
        if r["subject"] not in per_subject:
            per_subject[r["subject"]] = r["minutes"]
        else:
            per_subject[r["subject"]] += r["minutes"]
    for d in per_day:
        if per_day[d] >= goal:
            pass_days += 1
    with REPORT_PATH.open("w",encoding="utf-8") as f:
        f.write(f"学习报告\n")
        f.write(f"生成日期:{date.today().isoformat()}\n")
        f.write(f"每日目标: {goal} 分钟\n")
        f.write(f"打卡次数: {len(records)} 次\n")
        f.write(f"学习天数: {len(set(record["date"] for record in records))} 天\n")
        f.write(f"总时长: {total_minutes} 分钟\n")
        f.write(f"达标天数: {pass_days} 天\n")
        f.write(f"平均每天: {total_minutes / len(set(record["date"] for record in records)):.2f} 分钟\n")
        f.write(f"科目汇总:\n")
        for subject, minutes in per_subject.items():
            f.write(f"  {subject}: {minutes} 分钟\n")


def main():
    goal = read_goal()
    while True:
        print("\n===== 学习打卡本 =====")
        print(f"目标时间：{goal}分钟")
        print("1.打卡")
        print("2.查看记录")
        print("3.查看统计")
        print("4.生成报告")
        print("0.退出")
        choice = input("请选择:").strip()
        if choice == "1":
            subject = input("请输入科目:").strip()
            minutes = input("请输入学习时间(分钟):").strip()
            add_record(subject,int(minutes))
            print("打卡成功")
        elif choice == "2":
            records = read_records()
            show_records(records)
        elif choice == "3":
            records = read_records()
            show_stats(records,goal)
        elif choice == "4":
            records = read_records()
            save_report(records,goal)
            print("报告已生成")
        elif choice == "0":
            print("退出程序")
            break
        else:
            print("无效选择，请重新输入")


def compute_stats(records,goal):
    days = set()
    per_day = {}
    per_subject = {}
    total_min = 0
    date_pass = 0
    for record in records:
        days.add(record["date"])
        d = record["date"]
        s = record["subject"]
        if d not in per_day:
            per_day[d] = record["minutes"]
        else:
            per_day[d] += record["minutes"]
        if s not in per_subject:
            per_subject[s] = record["minutes"]
        else:
            per_subject[s] += record["minutes"]
        total_min += record["minutes"]
    for d in per_day:
        if per_day[d] >= goal:
            date_pass += 1
    if len(days) == 0:
        average_per_day = 0
    else:
        average_per_day = total_min / len(days)
    return {
        "total_days": len(days),
        "total_records": len(records),
        "total_minutes": total_min,
        "average_per_day": average_per_day,
        "pass_days": date_pass,
        "per_subject": per_subject
    }


if __name__ == "__main__":
    main()
