import time
from selenium.webdriver.common.by import By

URL_BASE = "https://marceloterencianiifpr.github.io/calculo-combustivel/"

def test_ambiente():
    assert True


def test_deve_exibir_titulo_da_pagina(driver_visivel):
    # Arrange
    titulo_esperado = "Consumo de Combustível"

    # Act
    driver_visivel.get(URL_BASE)

    # Assert
    assert driver_visivel.title == titulo_esperado


def test_deve_exibir_classifcacao_alto_para_consumo_menor_que_oito(driver_visivel):
    # Arrange
    distancia = 70
    litros = 10
    
    consumo_esperado = "7.00 km/L"
    classificacao_esperado = "Alto consumo"
    
    driver_visivel.get(URL_BASE)
    campo = driver_visivel.find_element(By.ID, "distancia") 
    campo2 = driver_visivel.find_element(By.ID, "litros")
    botao = driver_visivel.find_element(By.ID, "btn-calcular")
    
    

    # Act
    campo.clear()
    campo.send_keys(distancia)
    campo2.send_keys(litros)
    time.sleep(1)
    botao.click()
    time.sleep(1)

    # Assert
    consumo = driver_visivel.find_element(By.ID, "consumo")
    classificacao = driver_visivel.find_element(By.ID, "classificacao")
    assert consumo.text == consumo_esperado
    assert classificacao.text == classificacao_esperado


def test_deve_exibir_classifcacao_normal_para_consumo_igual_oito(driver_visivel):
    # Arrange
    distancia = 80
    litros = 10

    consumo_esperado = "8.00 km/L"
    classificacao_esperado = "Consumo normal"

    driver_visivel.get(URL_BASE)
    campo = driver_visivel.find_element(By.ID, "distancia")
    campo2 = driver_visivel.find_element(By.ID, "litros")
    botao = driver_visivel.find_element(By.ID, "btn-calcular")

    # Act
    campo.clear()
    campo.send_keys(distancia)
    campo2.send_keys(litros)
    time.sleep(1)
    botao.click()
    time.sleep(1)

    # Assert
    consumo = driver_visivel.find_element(By.ID, "consumo")
    classificacao = driver_visivel.find_element(By.ID, "classificacao")
    assert consumo.text == consumo_esperado
    assert classificacao.text == classificacao_esperado


def test_deve_exibir_classifcacao_normal_para_consumo_igual_nove(driver_visivel):
    # Arrange
    distancia = 90
    litros = 10

    consumo_esperado = "9.00 km/L"
    classificacao_esperado = "Consumo normal"

    driver_visivel.get(URL_BASE)
    campo = driver_visivel.find_element(By.ID, "distancia")
    campo2 = driver_visivel.find_element(By.ID, "litros")
    botao = driver_visivel.find_element(By.ID, "btn-calcular")

    # Act
    campo.clear()
    campo.send_keys(distancia)
    campo2.send_keys(litros)
    time.sleep(1)
    botao.click()
    time.sleep(1)

    # Assert
    consumo = driver_visivel.find_element(By.ID, "consumo")
    classificacao = driver_visivel.find_element(By.ID, "classificacao")
    assert consumo.text == consumo_esperado
    assert classificacao.text == classificacao_esperado


def test_deve_exibir_classifcacao_normal_para_consumo_igual_onze(driver_visivel):
    # Arrange
    distancia = 110
    litros = 10

    consumo_esperado = "11.00 km/L"
    classificacao_esperado = "Consumo normal"

    driver_visivel.get(URL_BASE)
    campo = driver_visivel.find_element(By.ID, "distancia")
    campo2 = driver_visivel.find_element(By.ID, "litros")
    botao = driver_visivel.find_element(By.ID, "btn-calcular")

    # Act
    campo.clear()
    campo.send_keys(distancia)
    campo2.send_keys(litros)
    time.sleep(1)
    botao.click()
    time.sleep(1)

    # Assert
    consumo = driver_visivel.find_element(By.ID, "consumo")
    classificacao = driver_visivel.find_element(By.ID, "classificacao")
    assert consumo.text == consumo_esperado
    assert classificacao.text == classificacao_esperado


def test_deve_exibir_classifcacao_normal_para_consumo_igual_doze(driver_visivel):
    # Arrange
    distancia = 120
    litros = 10

    consumo_esperado = "12.00 km/L"
    classificacao_esperado = "Consumo normal"

    driver_visivel.get(URL_BASE)
    campo = driver_visivel.find_element(By.ID, "distancia")
    campo2 = driver_visivel.find_element(By.ID, "litros")
    botao = driver_visivel.find_element(By.ID, "btn-calcular")

    # Act
    campo.clear()
    campo.send_keys(distancia)
    campo2.send_keys(litros)
    time.sleep(1)
    botao.click()
    time.sleep(1)

    # Assert
    consumo = driver_visivel.find_element(By.ID, "consumo")
    classificacao = driver_visivel.find_element(By.ID, "classificacao")
    assert consumo.text == consumo_esperado
    assert classificacao.text == classificacao_esperado


def test_deve_exibir_classifcacao_economico_para_consumo_maior_que_doze(driver_visivel):
    # Arrange
    distancia = 130
    litros = 10

    consumo_esperado = "13.00 km/L"
    classificacao_esperado = "Econômico"

    driver_visivel.get(URL_BASE)
    campo = driver_visivel.find_element(By.ID, "distancia")
    campo2 = driver_visivel.find_element(By.ID, "litros")
    botao = driver_visivel.find_element(By.ID, "btn-calcular")

    # Act
    campo.clear()
    campo.send_keys(distancia)
    campo2.send_keys(litros)
    time.sleep(1)
    botao.click()
    time.sleep(1)

    # Assert
    consumo = driver_visivel.find_element(By.ID, "consumo")
    classificacao = driver_visivel.find_element(By.ID, "classificacao")
    assert consumo.text == consumo_esperado
    assert classificacao.text == classificacao_esperado


def test_deve_exibir_consumo_invalido_para_distancia_zero(driver_visivel):
    # Arrange
    distancia = 0
    litros = 10

    consumo_esperado = "Inválido!"
    classificacao_esperado = "Não foi possível calcular o consumo para os valores informados!"

    driver_visivel.get(URL_BASE)
    campo = driver_visivel.find_element(By.ID, "distancia")
    campo2 = driver_visivel.find_element(By.ID, "litros")
    botao = driver_visivel.find_element(By.ID, "btn-calcular")

    # Act
    campo.clear()
    campo.send_keys(distancia)
    campo2.send_keys(litros)
    time.sleep(1)
    botao.click()
    time.sleep(1)

    # Assert
    consumo = driver_visivel.find_element(By.ID, "consumo")
    classificacao = driver_visivel.find_element(By.ID, "classificacao")
    assert consumo.text == consumo_esperado
    assert classificacao.text == classificacao_esperado
    

def test_deve_exibir_classificao_invalida_para_consumo_zero(driver_visivel):
    # Arrange
    distancia = 100
    litros = 0

    consumo_esperado = "Inválido!"
    classificacao_esperado = "Não foi possível calcular o consumo para os valores informados!"

    driver_visivel.get(URL_BASE)
    campo = driver_visivel.find_element(By.ID, "distancia")
    campo2 = driver_visivel.find_element(By.ID, "litros")
    botao = driver_visivel.find_element(By.ID, "btn-calcular")

    # Act
    campo.clear()
    campo.send_keys(distancia)
    campo2.send_keys(litros)
    time.sleep(1)
    botao.click()
    time.sleep(1)

    # Assert
    consumo = driver_visivel.find_element(By.ID, "consumo")
    classificacao = driver_visivel.find_element(By.ID, "classificacao")
    assert consumo.text == consumo_esperado
    assert classificacao.text == classificacao_esperado
    

def test_deve_exibir_classificao_invalida_para_consumo_menor_que_zero(driver_visivel):
    # Arrange
    distancia = 100
    litros = -10

    consumo_esperado = "Inválido!"
    classificacao_esperado = "Não foi possível calcular o consumo para os valores informados!"

    driver_visivel.get(URL_BASE)
    campo = driver_visivel.find_element(By.ID, "distancia")
    campo2 = driver_visivel.find_element(By.ID, "litros")
    botao = driver_visivel.find_element(By.ID, "btn-calcular")

    # Act
    campo.clear()
    campo.send_keys(distancia)
    campo2.send_keys(litros)
    time.sleep(1)
    botao.click()
    time.sleep(1)

    # Assert
    consumo = driver_visivel.find_element(By.ID, "consumo")
    classificacao = driver_visivel.find_element(By.ID, "classificacao")
    assert consumo.text == consumo_esperado
    assert classificacao.text == classificacao_esperado


def test_deve_exibir_consumo_invalido_para_distancia_menor_que_zero(driver_visivel):
    # Arrange
    distancia = -100
    litros = 10

    consumo_esperado = "Inválido!"
    classificacao_esperado = "Não foi possível calcular o consumo para os valores informados!"

    driver_visivel.get(URL_BASE)
    campo = driver_visivel.find_element(By.ID, "distancia")
    campo2 = driver_visivel.find_element(By.ID, "litros")
    botao = driver_visivel.find_element(By.ID, "btn-calcular")

    # Act
    campo.clear()
    campo.send_keys(distancia)
    campo2.send_keys(litros)
    time.sleep(1)
    botao.click()
    time.sleep(1)

    # Assert
    consumo = driver_visivel.find_element(By.ID, "consumo")
    classificacao = driver_visivel.find_element(By.ID, "classificacao")
    assert consumo.text == consumo_esperado
    assert classificacao.text == classificacao_esperado
