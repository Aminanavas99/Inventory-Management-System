#


# Sales and stock reduction.

import streamlit as st

Mall_list={'apple':{'id':1,'name':'apple','quantity':1,'price':20},'orange':{'id':2,'name':'orange','quantity':1,'price':18},
           'banana':{'id':3,'name':'banana','quantity':1,'price':10},'milk':{'id':4,'name':'milk','quantity':1,'price':20},
           'honey':{'id':5,'name':'honey','quantity':1,'price':150},'flour':{'id':6,'name':'flour','quantity':1,'price':50}}


import pickle
import os

FILE_NAME = "inventory.pkl"


def save_data():
    with open(FILE_NAME, 'wb') as file:
        pickle.dump(Mall_list, file)


def load_data():
    global Mall_list

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'rb') as file:
            Mall_list = pickle.load(file)
        data_changed = False

        # Add missing quantity field to old records
        for product in Mall_list:
            Mall_list[product].setdefault('quantity', 1)
            data_changed = True

        if data_changed:
            save_data()

    return Mall_list


load_data()




