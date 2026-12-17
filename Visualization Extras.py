 plots = sns.countplot(x="day", data=data)

 # Iterating over the bars one-by-one
 for bar in plots.patches:

     # Using Matplotlib's annotate function and 
     # passing the coordinates where the annotation shall be done
     # x-coordinate: bar.get_x() + bar.get_width() / 2
     # y-coordinate: bar.get_height()
     # free space to be left to make graph pleasing: (0, 8)
     # ha and va stand for the horizontal and vertical alignment
     plots.annotate(format(bar.get_height(), '2f'),
     (bar.get_x() + bar.get_width() / 2,
    bar.get_height()), ha='center', va='center',
    size=10, xytext=(0, 8),
    textcoords='offset points')

 # Setting the label for x-axis
 plt.xlabel("Day")

 # Setting the label for y-axis
 plt.ylabel("Number of visits")

 # Setting the title for the graph 
 plt.title("This is an annotated barplot")

 # Finally showing the plot
 plt.show()
 sns.relplot(x="timepoint", y="signal", kind="line", data=df)
 sns.replot(x="timepoint", y="signal", ci='sd', kind="line", data=df)
 x1 = [1,2,3,4,5]
 y1 = [24,34,2,18,22]

 x2 = [2,5,6,7,8]
 y2 = [12, 16, 20, 8, 4]

 plt.plot(x1, y1, color='orange', label='Data 1')
 plt.plot(x2, y2, color='green', label='Data 2')
 plt.legend()
 plt.show()