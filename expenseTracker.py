# Write your code here :-)
expenseNames = []
expenseCosts = []
expenseDescriptions = []
go = 1
action = 0
while go == 1:
    print('1-Add an expense; 2-Remove an expense; 3-Update expense; 4-Expense Summary; 5-View expenses')
    action = input('>')
    if int(action) == 1:
        print('Name of the expense')
        expenseName = input('>')
        print('Cost of the expense')
        expenseCost = int(input('>'))
        print('Description of the expense')
        expenseDes = input('>')
        expenseNames.append(expenseName)
        expenseCosts.append(expenseCost)
        expenseDescriptions.append(expenseDes)
    elif int(action) == 2:
        print('Which expense would you like to remove?')
        removeExpense = input('>')
        removeExpense = int(removeExpense) - 1
        expenseNames.pop(removeExpense)
        expenseCosts.pop(removeExpense)
        expenseDescriptions.pop(removeExpense)
    elif int(action) == 3:
        print('Which expense would you like to update')
        updateExpense = input('>')
        updateExpense = int(updateExpense) - 1
        print('What will be the new title?')
        expenseName = input('>')
        print('What will be the new cost?')
        expenseCost = int(input('>'))
        print('What will be the new description')
        expenseDes = input('>')
        expenseNames[updateExpense] = expenseName
        expenseCosts[updateExpense] = expenseCost
        expenseDescriptions[updateExpense] = expenseDes
    elif int(action) == 4:
        totalItems = len(expenseNames)
        totalCost = 0
        for x in expenseCosts:
            totalCost = totalCost + x
        print('You have a total of ' + str(totalItems) + ' in your expenses')
        print('You have spent a total of $' + str(totalCost) + ' dollars')
    else:
        index = 0
        for x in expenseNames:
            print(x + ' $' + str(expenseCosts[index]) + '    ' + expenseDescriptions[index])
            index = index + 1
    print('Do you want to keep using the program? 0-NO; 1-YES')
    go = int(input('>'))