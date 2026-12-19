import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('Book1.csv')

print(df)

average_marks = df['MARKS'].mean()
print("Average Marks: ",average_marks)

plt.bar(df['NAME'],df['MARKS'])
plt.title('Students VS Marks')
plt.xlabel('Students')
plt.ylabel('Marks')
plt.show()

plt.scatter(df['ROLL NO.'], df['MARKS'])
plt.title('Students VS Marks')
plt.xlabel('Students')
plt.ylabel('Marks')
plt.show()

corr = df[['ROLL NO.', 'MARKS']].corr()
plt.imshow(corr, cmap='coolwarm')
plt.colorbar()
plt.xticks([0, 1], ['ROLL NO.', 'MARKS'])
plt.yticks([0, 1], ['ROLL NO.', 'MARKS'])
plt.title('Correlation Heatmap')
plt.show()