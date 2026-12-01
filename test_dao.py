from database.dao import DAO


dao = DAO()
collegamenti = dao.read_all_collegamenti()
counter = 0
for c in collegamenti:
    if c.importo_medio >= 300:
        print(c)
        counter += 1

print(counter)