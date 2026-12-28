"""comptes.py <url> <base> : donne le mot de passe demo1234 aux comptes demo.* (le générateur les crée sans mot de passe)."""
import sys
import xmlrpc.client

url, base = sys.argv[1:3]
uid = xmlrpc.client.ServerProxy(url + '/xmlrpc/2/common').authenticate(base, 'admin', 'admin', {})
modeles = xmlrpc.client.ServerProxy(url + '/xmlrpc/2/object')
ids = modeles.execute_kw(base, uid, 'admin', 'res.users', 'search', [[('login', 'like', 'demo.%')]])
for identifiant in ids:
    modeles.execute_kw(base, uid, 'admin', 'res.users', 'write', [[identifiant], {'password': 'demo1234'}])
print(len(ids), "comptes demo.* : mot de passe demo1234")
