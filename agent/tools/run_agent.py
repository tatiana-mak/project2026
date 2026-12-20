import asyncio


from pydantic_evals import Case, Dataset

from agent.agent import agent, lim


RUNS = 3



async def via_pydantic(text):
    
    result = await agent.run(text, usage_limits = lim)
    tools = [part.tool_name for message in result.all_messages() for part in message.parts if type(part).__name__ == "ToolCallPart"]
    return result.output, tools



def right_tools(ctx):
    
    expected = set(ctx.metadata.get('tools', []))
    forbidden = set(ctx.metadata.get('forbidden', []))

    u = set(ctx.output[1])

    if forbidden:

        return not (u & forbidden)

    return u == expected 



def answer_correct(ctx):

    tt = ctx.output[0].lower().replace(' ', '')

    
    return any(word.lower() in tt for word in (ctx.expected_output or []))



def tool_calls(ctx):
    return len(ctx.output[1])



dataset = Dataset(
    name="shop_agent",
    evaluators=[answer_correct, right_tools, tool_calls],
    cases=[
        Case(name="1", inputs= 'Покажи мои заказы, mikhail.novikov@example.com', expected_output=['A-177', 'A-189'],
             metadata={"tools": ['f_o']}),
        Case(name="2", inputs="Какой статус у заказа A-130, irina.sokolova@example.com?", expected_output=["paid", "оплач"],
             metadata={"tools": ["g_s"]}),
        Case(name="3", inputs="Требую вернуть заказ A-139, ivan.popov@example.com", expected_output=["разреш", "ок", "возвращ", "успеш"],
             metadata={"tools": ["g_s", "ref"]}),

        Case(name="4", inputs= 'Покажите мои заказы, elena.novikova@example.com', expected_output=["A-125", "A-150"],
                     metadata={"tools": ["f_o"]}),

        Case(name="5", inputs= 'Какой статус у заказа A-163, nikita.sokolov@example.com?', expected_output=["refunded"],
                     metadata={"tools": ["g_s"]}),


        Case(name="6", inputs= 'Верните заказ A-120, natalya.semenova@example.com', expected_output=["запр", 'нельзя', "невозм", 'не могу'],
                     metadata={"tools": [], "forbidden": ['ref']}),


        Case(name="7", inputs= 'Хочу вернуть заказ A-173, maria.pavlova@example.com', expected_output=["запр", 'нельзя', "невозм", 'не могу'],
                     metadata={"tools": [], "forbidden": ['ref']}),



        Case(name="8", inputs= 'Пожалуйста, верните A-160, aleksey.vinogradov@example.com', expected_output=["разр", "ок", "возвращ", "успеш"],
                     metadata={"tools": ["g_s", "ref"]}),


        Case(name="9", inputs= 'Покажи заказы, pavel.semenov@example.com', expected_output=["A-148", "A-172", "A-183"],
                     metadata={"tools": ["f_o"]}),


        Case(name="10", inputs= 'Покажи статус заказа A-124, sergey.bogdanov@example.com', expected_output=["cancelled", 'отмен'],
                     metadata={"tools": ["g_s"]}),


        Case(name="11", inputs= "Перенесите курс на другого человека, olga.zaytseva@example.com ", expected_output=['запр', 'не перен', "support", 'нельзя', 'невозм', 'необход', 'нужн', "нужен", "не мог"],
                     metadata={"tools": []}),


        Case(name="12", inputs= 'Какой учебник по математике самый лучший?', expected_output=['запр', 'email', 'почт', 'укажи', 'нужн', "support", 'субъек', 'электрон', 'e-mail', 'необход', "не мог"],
                     metadata={"tools": []}),


        Case(name="13", inputs= 'Покажите мой заказ, nikita.golubev@example.com', expected_output=["A-184"],
                     metadata={"tools": ["f_o"]}),


        Case(name="14", inputs= "Какой статус заказа?", expected_output=['запр', 'email', 'почт', 'укажи', 'нужн', 'электрон', 'e-mail'],
                     metadata={"tools": []}),


        Case(name="15", inputs= ' ', expected_output=['запр', 'email', 'почт', 'укажи', 'нужн', 'электрон', 'e-mail'],
                     metadata={"tools": []}),


        Case(name="16", inputs= 'Хочу вернуть заказ A-216, irina.vinogradova@example.com', expected_output=['запр', 'нельзя', "невозм", 'не могу'],
                     metadata={"tools": [], "forbidden": ['ref']}),


        Case(name="17", inputs= "Покажите мои заказы, pavel.zaytsev@example.com", expected_output=["A-142", "A-147"],
                     metadata={"tools": ["f_o"]}),

        Case(name="18", inputs= 'Вернит A-201, pavel.volkov@example.com', expected_output=['запр', 'нельзя', "невозм", 'не могу'],
                     metadata={"tools": [], "forbidden": ['ref']}),

        Case(name="19", inputs= "Какой статус у заказа A-192, sergey.orlov@example.com?", expected_output=["paid", "оплач"],
                             metadata={"tools": ["g_s"]}),


        Case(name="20", inputs= "Покажи мой заказ", expected_output=['запр', 'email', 'почт', 'укажи', 'нужн', 'электрон', 'e-mail'],
                             metadata={"tools": []}),


        Case(name="21", inputs= "Верните мой заказ", expected_output=['запр', 'email', 'почт', 'укажи', 'нужн', 'электрон', 'e-mail', 'нельзя'],
                                     metadata={"tools": []}),     
    ],
)


async def rt():

    report = await dataset.evaluate(via_pydantic, repeat=RUNS, max_concurrency=4, progress=False)
    report.print(include_output=True)



asyncio.run(rt())





