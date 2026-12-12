 plt.pie(data.groupby('day').size(), autopct='%.2f', labels=['Fri','Sat','Sun','Thur'],
     labeldistance=1.15, wedgeprops = { 'linewidth' : 2, 'edgecolor' : 'white'})
 df.plot.area(x='timepoint',y='signal', alpha=0.6)
 df.plot(df['temperature'])