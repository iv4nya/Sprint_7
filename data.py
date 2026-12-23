TEST_USER_CREDENTIALS = {
    "login": "ninja",
    "password": "1234",
    "firstName": "saske"
}

INVALID_COURIER_CREDENTIALS_CREATE_COURIER = [
    {
        'password': 'qwerty123',
        'firstName': 'Ivan'
    },
    {
        'login': 'testcourier123',
        'firstName': 'Ivan'
    }
]

INVALID_COURIER_CREDENTIALS_LOGIN = [
    {
        'login': 'testcourier123'
    },
    {
        'password': 'I123321'
    }
]

ORDER_BODY_WITH_TWO_COLOURS = {
    "firstName": "Naruto",
    "lastName": "Uchiha",
    "address": "Konoha, 142 apt.",
    "metroStation": 4,
    "phone": "+7 800 355 35 35",
    "rentTime": 5,
    "deliveryDate": "2020-06-06",
    "comment": "Saske, come back to Konoha",
    "color": [
        "BLACK",
        "GRAY"
    ]
}

ORDER_BODY_WITH_ONE_COLOUR = [
    {
        "firstName": "Naruto",
        "lastName": "Uchiha",
        "address": "Konoha, 142 apt.",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2020-06-06",
        "comment": "Saske, come back to Konoha",
        "color": [
            "BLACK"
        ]   
    },
    {
        "firstName": "Naruto",
        "lastName": "Uchiha",
        "address": "Konoha, 142 apt.",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2020-06-06",
        "comment": "Saske, come back to Konoha",
        "color": [
            "GRAY"
        ]
    }
]

ORDER_BODY_WITHOUT_COLOURS = {
    "firstName": "Naruto",
    "lastName": "Uchiha",
    "address": "Konoha, 142 apt.",
    "metroStation": 4,
    "phone": "+7 800 355 35 35",
    "rentTime": 5,
    "deliveryDate": "2020-06-06",
    "comment": "Saske, come back to Konoha",
    "color": []
}