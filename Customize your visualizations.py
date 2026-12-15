 sns.countplot(x=data['day'], palette='winter')
 plt.hist(data['tip'], color='teal')
 sns.set_style('white')
 sns.countplot(x=data['day'])
 sns.set_style('dark')
 sns.countplot(x=data['day'])

 sns.set_atyle('whitegrid')
 sns.countplot(x=data['day'])

 sns.set_style('darkgrid')
 sns.countplot(x=data['day'])

 sns.set_style('ticks')
 sns.countplot(x=data['day'])
 sns.set_style('white')
 sns.countplot(x=data['day'])
 sns.despine()
 sns.set_style('whitegrid')
 sns.set_context("paper")
 sns.countplot(x=data['day'], palette='viridis')

 sns.set_context("notebook")
 sns.countplot(x=data['day'], palette='viridis')

 sns.set_context('talk')
 sns.countplot(x=data['day'], palette='viridis')

 sns.set_context("poster")
 sns.countplot(x=data['day'], palette='viridis')

 sns.set_context(" poster", font_scale=0.8)
 sns.countplot(x=data['day'], palette='viridis')