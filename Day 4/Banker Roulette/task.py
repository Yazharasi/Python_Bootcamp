friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]


friends_name = ["Mary","Lang","Angela","Mitra","Shan","Lee", "Ritu", "Mira"]

# using known methods
random_num = random.randint(0,len(friends_name)-1)
print(friends_name[random_num])

# using choice method
print(random.choice(friends_name))
