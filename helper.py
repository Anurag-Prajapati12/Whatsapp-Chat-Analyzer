from urlextract import URLExtract
from wordcloud import WordCloud
from collections import Counter
import pandas as pd
import emoji

def fetch_stats(selected_user,df):
    if selected_user!='overall':
        df=df[df['user']==selected_user]

    #fetch num of messages
    num_messages=df.shape[0]

    #fetch nuj of words
    words=[]
    for i in df['messages']:
        words.extend(i.split())

    #fetch num of media shared
    num_media_messages=df[df['messages']=='<Media omitted>\n'].shape[0]

    #fetch num of links shared
    links=[]
    extractor = URLExtract()
    for messages in df['messages']:
        links.extend(extractor.find_urls(messages))

    return num_messages,len(words),num_media_messages,len(links)

def most_busy_users(df):
    x=df['user'].value_counts().head()
    df = round((df['user'].value_counts()/df.shape[0])*100,2).reset_index().rename(columns={'user':'name','count':'percent'})
    return x,df

def create_wordcloud(selected_user,df):
    if selected_user!='overall':
        df=df[df['user']==selected_user]
    temp = df[df['user'] != 'group_notification']
    temp = temp[temp['messages'] != '<Media omitted>\n']
    temp = temp[~temp['messages'].str.contains("edited", case=False, na=False)]
    temp = temp[~temp['messages'].str.contains("deleted", case=False, na=False)]

    f = open(r"stop_hinglish.txt", 'r')
    stop_words = f.read()

    words = []
    for message in temp['messages']:
        for word in message.lower().split():
            if word not in stop_words:
                words.append(word)

    wc=WordCloud(width=500,height=500,background_color='white',min_font_size=10)
    df_wc=wc.generate(" ".join(words))
    return df_wc

def most_common_words(selected_user,df):
    if selected_user!='overall':
        df=df[df['user']==selected_user]
    temp = df[df['user'] != 'group_notification']
    temp = temp[temp['messages'] != '<Media omitted>\n']
    temp = temp[~temp['messages'].str.contains("edited", case=False, na=False)]
    temp = temp[~temp['messages'].str.contains("deleted", case=False, na=False)]

    f = open(r"stop_hinglish.txt", 'r')
    stop_words = f.read()

    words = []
    for message in temp['messages']:
        for word in message.lower().split():
            if word not in stop_words:
                words.append(word)

    words_count = pd.DataFrame(Counter(words).most_common(20))
    words_count.rename(columns={0: 'words', 1: 'frequency'}, inplace=True)

    return words_count

def emoji_helper(selected_user,df):
    if selected_user!='overall':
        df=df[df['user']==selected_user]
    emojis = []
    for message in df['messages']:
        emojis.extend([c for c in message if emoji.is_emoji(c)])
    emojis_count=pd.DataFrame(Counter(emojis).most_common(len(Counter(emojis))))

    return emojis_count

def monthly_timeline(selected_user,df):
    if selected_user!='overall':
        df=df[df['user']==selected_user]
    timeline = df.groupby(['year', 'month_num', 'month']).count()['messages'].reset_index()
    time = []
    for i in range(timeline.shape[0]):
        time.append(timeline['month'][i] + '-' + str(timeline['year'][i]))
    timeline['time'] = time

    return timeline

def daily_timeline(selected_user,df):
    if selected_user!='overall':
        df=df[df['user']==selected_user]
    timeline = df.groupby(df['only_date']).count()['messages'].reset_index()

    return timeline

def weekly_activity_map(selected_user,df):
    if selected_user!='overall':
        df=df[df['user']==selected_user]

    return df['day_name'].value_counts()\

def monthly_activity_map(selected_user,df):
    if selected_user!='overall':
        df=df[df['user']==selected_user]

    return df['month'].value_counts()

def activity_heatmap(selected_user,df):
    if selected_user!='overall':
        df=df[df['user']==selected_user]
    user_heatmap=df.pivot_table(index='day_name', columns='period', values='messages', aggfunc='count').fillna(0)

    return user_heatmap

