import pandas as pd
import re
import sys

# Expect input from stdin or a file passed as argument

def parse_line(line: str):
    # using patterns like 時間：09:00~09:30，內容：報到，講者：無
    parts = re.split(r'[，,]', line.strip())
    data = {}
    for part in parts:
        if '時間' in part:
            data['Time'] = part.split('：',1)[1].strip()
        elif '內容' in part:
            data['Content'] = part.split('：',1)[1].strip()
        elif '講者' in part:
            data['Speaker'] = part.split('：',1)[1].strip()
    return data


def main():
    # read either from stdin or a hardcoded multiline string
    if not sys.stdin.isatty():
        text = sys.stdin.read()
    elif len(sys.argv) > 1:
        with open(sys.argv[1], 'r', encoding='utf-8') as f:
            text = f.read()
    else:
        # sample text if nothing provided
        text = '''時間：09:00~09:30，內容：報到，講者：無
時間：09:30~09:40，內容：開場致詞，講者：王教授
時間：09:40~10:05，內容：從 MWC 2026 到 6G：AI-RAN 標準、開源與互通測試的最新進展，講者： 劉教授
時間：10:05~10:30，內容：基於 O-RAN 開放介面的 ISAC 無線感知技術，講者：陳教授
時間：10:30~10:50，內容：Break，講者：無
時間：10:50~11:20，內容：Federated Foundational Models in AI-RAN：Practical and Forward Looking Perspective，講者：教學團隊
時間：11:20~12:00，內容：O-RAN 環境與各模組化功能介紹，講者：教學團隊
時間：12:00~13:30，內容：Lunch，講者：無
時間：13:30~14:00，內容：O-RAN 開源軟體組織簡介，講者：教學團隊
時間：14:00~14:30，內容：O-RAN 實驗環境建置教學，講者：教學團隊
時間：14:30~14:50，內容：Break，講者：無
時間：14:50~15:50，內容：O-RAN xApps 實作建置教學，講者：教學團隊
時間：15:50~16:30，內容：現場討論時間，講者：教學團隊
'''
    lines = [l for l in text.splitlines() if l.strip()]
    records = [parse_line(l) for l in lines]
    df = pd.DataFrame(records, columns=['Time','Content','Speaker'])
    df.to_excel('timetable.xlsx', index=False)
    print('Generated timetable.xlsx')

if __name__ == '__main__':
    main()
