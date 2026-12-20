import logging

import logging.config


LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': False,

    'formatters': {
        'default_formatter': {
            'format': '%(asctime)s %(name)s %(levelname)s %(message)s'
        },
    },

    'handlers': {
        'file_handler': {
            'class': 'logging.FileHandler',
            'formatter': 'default_formatter',
            'filename': 'artifacts/app.log',
            'mode': 'w'
        },
    },

    'loggers': {
        'main': {
            'handlers': ['file_handler'],
            'level': 'INFO',
            'propagate': True
        },
        
    }
}


def a_logging():
    logging.config.dictConfig(LOGGING_CONFIG)
