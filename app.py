import matplotlib.pyplot as plt
import streamlit as st
import preprocessor,helper
import seaborn as sns
st.sidebar.title('Whatsapp Chat Analyzer')
uploaded_file=st.sidebar.file_uploader('choose a file')
if uploaded_file is not None:
    bytes_data = uploaded_file.getvalue()
    data=bytes_data.decode('utf-8')
    df=preprocessor.preprocess(data)

    #fetch unique data
    user_list=df['user'].unique().tolist()
    user_list.remove('group_notification')
    user_list.sort()
    user_list.insert(0,'overall')
    selected_user=st.sidebar.selectbox('Show Analysis wrt',user_list)

    if st.sidebar.button('Show Analysis'):
        st.title('Top Statistics')
        col1, col2, col3, col4=st.columns(4)

        num_messages,words,num_media_messages,links=helper.fetch_stats(selected_user,df)

        with col1:
            st.header('total message')
            st.title(num_messages)
            #st.metric('total messages',num_messages)

        with col2:
            st.header('total words')
            st.title(words)
            #st.metric('total words',words)

        with col3:
            st.header('media shared')
            st.title(num_media_messages)

        with col4:
            st.header('links shared')
            st.title(links)

        #monthly timeline
        st.title('Monthly Timeline')
        timeline=helper.monthly_timeline(selected_user,df)
        fig,ax=plt.subplots()
        ax.plot(timeline['time'],timeline['messages'],color='green')
        plt.xticks(rotation='vertical')
        st.pyplot(fig)

        #daily timeline
        st.title('Daily Timeline')
        date_timeline=helper.daily_timeline(selected_user,df)
        fig,ax=plt.subplots()
        ax.plot(date_timeline['only_date'],date_timeline['messages'],color='green')
        plt.xticks(rotation='vertical')
        st.pyplot(fig)

        #activity map
        st.title('Activity Map')
        col1,col2=st.columns(2)
        with col1:
            st.header("Most busy day")
            busy_day=helper.weekly_activity_map(selected_user,df)
            fig,ax=plt.subplots()
            ax.bar(busy_day.index,busy_day.values)
            plt.xticks(rotation='vertical')
            st.pyplot(fig)
        with col2:
            st.header("Most busy month")
            busy_month=helper.monthly_activity_map(selected_user,df)
            fig,ax=plt.subplots()
            ax.bar(busy_month.index,busy_month.values,color='orange')
            plt.xticks(rotation='vertical')
            st.pyplot(fig)

        #activity heatmap
        st.title('Weekly Activity Map')
        user_heatmap=helper.activity_heatmap(selected_user,df)
        fig,ax=plt.subplots()
        ax=sns.heatmap(user_heatmap)
        st.pyplot(fig)


        #finding the most busiest user in the group(Group level)
        if selected_user=='overall':
            st.title('Most Busy User')
            x,busy_df = helper.most_busy_users(df)
            fig,ax=plt.subplots()
            col1,col2=st.columns(2)

            with col1:
                ax.bar(x.index,x.values)
                plt.xticks(rotation='vertical')
                st.pyplot(fig)

            with col2:
                st.dataframe(busy_df)

        #WordCloud
        st.title("WordCloud")
        df_wc=helper.create_wordcloud(selected_user,df)
        fig,ax=plt.subplots()
        ax.imshow(df_wc)
        st.pyplot(fig)

        #most common words
        st.title('Most Common Words')
        col5,col6=st.columns(2)
        with col5:
            words_count=helper.most_common_words(selected_user,df)
            st.dataframe(words_count)
        with col6:
            fig,ax=plt.subplots()
            ax.bar(words_count['words'],words_count['frequency'])
            plt.xticks(rotation='vertical')
            st.pyplot(fig)

        #emoji analysis
        st.title('Emoji Analysis')
        emojis=helper.emoji_helper(selected_user,df)

        col1,col2=st.columns(2)
        with col1:
            st.dataframe(emojis)
        with col2:
            fig,ax = plt.subplots()
            ax.pie(emojis[1].head(10),labels=emojis[0].head(10),autopct='%1.0f%%')
            st.pyplot(fig)