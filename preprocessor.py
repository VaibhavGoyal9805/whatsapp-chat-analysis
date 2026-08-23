import re
import pandas as pd

def preprocess(data):

    pattern = r'\d{1,2}[/-]\d{1,2}[/-]\d{2,4},?\s\d{1,2}:\d{2}\s?(?:AM|PM)?\s-\s'

    messages = re.split(pattern, data)[1:]
    dates = re.findall(pattern, data)

    df = pd.DataFrame({
        'raw_message': messages,
        'message_date': dates
    })

    df['message_date'] = df['message_date'].str.replace(' - ', '', regex=False)
    df['date'] = pd.to_datetime(df['message_date'], errors='coerce')

    # Split user & message
    users = []
    messages_clean = []

    for message in df['raw_message']:
        entry = re.split(r'([^:]+):\s', message)
        if len(entry) >= 3:
            users.append(entry[1])
            messages_clean.append(entry[2])
        else:
            users.append('group_notification')
            messages_clean.append(entry[0])

    df['user'] = users
    df['message'] = messages_clean
    df.drop(columns=['raw_message'], inplace=True)

    # Time features
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month_name()
    df['month_num'] = df['date'].dt.month
    df['day'] = df['date'].dt.day
    df['day_name'] = df['date'].dt.day_name()
    df['hour'] = df['date'].dt.hour

    return df