# The trip, read from the file next door.
# Run it from inside the data folder: cd data, then python3 ../src/trip.py

TICKET = 10

signups = []
for line in open('signups.txt'):
    parts = line.strip().split(',')
    signups.append({'family': parts[0], 'people': int(parts[1]), 'paid': parts[2]})

people = 0
money = 0
for s in signups:
    people = people + s['people']
    if s['paid'] == 'yes':
        money = money + s['people'] * TICKET

print('families', len(signups))
print('people', people)
print('money already paid', money)
