
import pandas as pd

#load your Sysmon CSV
df = pd.read_csv('/mnt/data/SysmonCsvLogs.csv')

#filter ONLY Process Creation events (Event ID 1)
pc_df = df[df["Event ID"] == 1]


#function to extract fields embedded inside the Task Category block
def parse_task_category_block(block):
    parsed = {}
    for line in block.splitlines():
        if ": " in line:
            key, value = line.split(": ", 1)
            parsed[key.strip()] = value.strip()
    return parsed


#apply parser to every process creation row, merging fields into columns
records = []
for row in pc_df.itertuples(index=False):
    base = {
        'Level': getattr(row, 'Level', None),
        'DateTime_Local': getattr(row, 'Date and Time', None),
        'Source': getattr(row, 'Source', None),
        'EventID': getattr(row, 'Event ID', None),
    }

    parsed = parse_task_category_block(getattr(row, 'Task Category', ''))  
    base.update(parsed)

    records.append(base)

clean_df = pd.DataFrame(records)


#save cleaned dataset to new CSV
output_path = '/mnt/data/SysmonProcessClean.csv'
clean_df.to_csv(output_path, index=False)

output_path
