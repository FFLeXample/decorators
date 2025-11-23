import types
import datetime

def logger(old_function): 
        def new_function(*args, **kwargs):
            with open('main.log', 'a+', encoding='utf-8') as f:
                args_log = list(args)
                kwargs_log = dict(kwargs)
                date = datetime.datetime.now()
                func_name = old_function.__name__
                f.write(f"{str(date)}, {str(args_log)}, {str(kwargs_log)}, {func_name}, {old_function(*args, **kwargs)}\n")
            return old_function(*args, **kwargs) 
        return new_function
    
@logger
def flat_generator(list_of_lists):
    tmp_list = []
    for item in list_of_lists:
        tmp_list.extend(item)

    for item in tmp_list:
            yield item


def test_2():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

    assert isinstance(flat_generator(list_of_lists_1), types.GeneratorType)



if __name__ == '__main__':
    test_2()