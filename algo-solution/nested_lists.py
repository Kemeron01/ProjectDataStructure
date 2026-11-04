## this is a solution for an algorithm from HackerRank

if __name__ == '__main__':
    students = []
    for _ in range(int(input())):
        name = input()
        score = float(input())
        students.append([name, score])
        
    scores = []
    for s in students:
        if s[1] not in scores:
            scores.append(s[1])
    scores.sort()
    second_score = scores[1]
    
    names = []
    for s in students:
        if s[1] == second_score:
            names.append(s[0])
    names.sort()
    
    for i in names:
        print(i)