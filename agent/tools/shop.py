import json

import sqlite3

from pathlib import Path

d = Path('shop/shop.db')

s = '2026-12-15'


def f_o(email: str) -> str:

    """ Найти заказы покупателя по email """

    if '@' not in email:

        return 'необходим email'

    c = sqlite3.connect(d)

    r = c.execute('SELECT id, course_id, amount, status, created_at, progress_pct ' 
                  'FROM orders WHERE customer_id = (SELECT id FROM customers WHERE email = ?)',
                  (email,),).fetchall()


    c.close()

    return json.dumps({'orders': r})



def g_s(order_id: str, email: str) -> str:


    """ Статус заказа по id и email """

    if '@' not in email:
    
            return 'необходим email'


    c = sqlite3.connect(d)

    r = c.execute(

         'SELECT o.id, o.status, o.amount, o.created_at, o.progress_pct, c.title '

         'FROM orders o JOIN courses c ON c.id = o.course_id '

         'WHERE o.id = ? AND o.customer_id = (SELECT id FROM customers WHERE email = ?)',

         (order_id, email),


    ).fetchone()


    c.close()


    if not r:

         return 'заказщ не найден или email не совпадает'


    return json.dumps({'order': r})



def ref(order_id: str, email: str) -> str:


     """ Возврат заказа по id и email. Только если возврат разрешен. Не вызывай ref на запрет, сначала g_s, если нельзя, то ответь нельзя"""

     if '@' not in email:
         
                 return 'необходим email'


     c = sqlite3.connect(d)


     r = c.execute(

           'SELECT o.id, o.status, o.amount, o.created_at, o.progress_pct, c.start_date, c.status AS course_status '

           'FROM orders o JOIN courses c ON c.id = o.course_id '

           'WHERE o.id = ? AND o.customer_id = (SELECT id FROM customers WHERE email = ?)',

           (order_id, email)

     ).fetchone()

     c.close()


     if not r:

           return 'заказ не найден или email не совпадает'


     id1, stat, am, cr, pr, st,cstat = r

     if stat == 'refunded':

           return 'возврат был'

     if stat == 'cancelled':
     
                return 'заказ был отменен'


     if st > s:

            return json.dumps({'refund': 'разрешен', 'amount': am})


     if cstat == 'running' and cr >= '2026-12-01' and pr < 30:

            return json.dumps({'refund': 'разрешен', 'amount': am})


     return json.dumps({'refund': 'нельзя'}) 

            

     



     

     

    

    