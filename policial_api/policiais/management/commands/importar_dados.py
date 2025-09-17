import json
from datetime import datetime

from django.core.management.base import BaseCommand

from policiais.models import Policial


class Command(BaseCommand):
    help = "Importa dados de um arquivo JSON para o modelo Policial"

    def add_arguments(self, parser):
        parser.add_argument(
            "arquivo_json", type=str, help="Caminho para o arquivo JSON"
        )

    def handle(self, *args, **kwargs):
        arquivo_json = kwargs["arquivo_json"]

        # Função para formatar a data no formato 'dd/mm/yyyy' ou '30 DE ABRIL DE 2019'
        def parse_date(date_str):
            if date_str and date_str.strip():
                try:
                    # Tenta converter datas no formato dd/mm/yyyy
                    return datetime.strptime(date_str, "%d/%m/%Y").date()
                except ValueError:
                    # Se não for possível, tenta com o mês por extenso
                    months = {
                        "JANUARY": "01",
                        "FEBRUARY": "02",
                        "MARCH": "03",
                        "APRIL": "04",
                        "MAY": "05",
                        "JUNE": "06",
                        "JULY": "07",
                        "AUGUST": "08",
                        "SEPTEMBER": "09",
                        "OCTOBER": "10",
                        "NOVEMBER": "11",
                        "DECEMBER": "12",
                    }
                    for month in months:
                        if month in date_str.upper():
                            month_num = months[month]
                            day, year = date_str.split(" DE ")
                            return datetime.strptime(
                                f"{day} {month_num} {year}", "%d %m %Y"
                            ).date()
            return None

        # Função para tratar valores numéricos com vírgula ou vazios
        def parse_number(number_str):
            if isinstance(number_str, str):
                try:
                    # Substitui vírgula por ponto, se necessário
                    return float(number_str.replace(",", ".")) if number_str else None
                except ValueError:
                    return None
            elif isinstance(
                number_str, (int, float)
            ):  # Se for número, apenas retorna o valor
                return float(number_str)
            return None  # Caso contrário, retorna None

        # Função para garantir que o valor de 'ord' seja numérico
        def parse_integer(value):
            try:
                return int(value) if value else 0  # Se vazio, retorna 0
            except (ValueError, TypeError):
                return 0  # Retorna 0 se não puder ser convertido

        try:
            with open(arquivo_json, "r", encoding="utf-8") as file:
                dados = json.load(file)

                for item in dados:
                    # Ajustando o valor de cada campo ao importá-lo
                    ord_value = parse_integer(item.get("ORD", ""))
                    inclusao_date = parse_date(
                        item.get("INCLUSÃO")
                    )  # Garantindo que 'inclusao' tenha valor
                    ultima_promocao_date = (
                        parse_date(item.get("DATA ÚLTIMA PROMOÇÃO"))
                        if item.get("DATA ÚLTIMA PROMOÇÃO")
                        else None
                    )
                    nascimento_date = (
                        parse_date(item.get("NASCIMENTO"))
                        if item.get("NASCIMENTO")
                        else datetime(1900, 1, 1).date()
                    )  # Data padrão se estiver ausente
                    cnh_validade_date = (
                        parse_date(item.get("CNH_VALIDADE"))
                        if item.get("CNH_VALIDADE")
                        else None
                    )

                    Policial.objects.create(
                        ord=ord_value,
                        area=item.get("ÁREA", ""),
                        upm=item.get("UPM", ""),
                        municipio=item.get("MUNICÍPIO", ""),
                        posto_grad=item.get("POSTO", ""),
                        quadro=item.get("QUADRO", ""),
                        numero_barra=item.get("Nº", ""),  # Correção para 'numero_barra'
                        barra=item.get("BARRA", ""),
                        nome_guerra=item.get("NOME DE GUERRA", ""),
                        nome_completo=item.get("NOME COMPLETO", ""),
                        upm_classificado=item.get("UPM_CLASSIFICADO", ""),
                        upm_servindo=item.get("UPM_SERVINDO", ""),
                        situacao=item.get("SITUAÇÃO", ""),
                        atividade=item.get("ATIVIDADE", ""),
                        destino=item.get("DESTINO", ""),
                        local=item.get("LOCAL", ""),
                        comportamento=item.get("COMPORTAMENTO", ""),
                        camiseta=item.get("CAMISETA", ""),
                        gandola=item.get("GANDOLA", 0),
                        calca=item.get("CALÇA", 0),
                        pe=item.get("PÉ", 0),
                        cobertura=item.get("COBERTURA", 0),
                        inclusao=inclusao_date,
                        data_ultima_promocao=ultima_promocao_date,
                        matricula=item.get("MATRÍCULA", ""),
                        id_ci_pmma=item.get("CI_PMMA", ""),
                        cpf=item.get("CPF", ""),
                        nascimento=nascimento_date,  # Agora está garantido que tem uma data válida
                        email=item.get("E-MAIL", ""),
                        cnh_registro=item.get("CNH_REGISTRO", ""),
                        cnh_validade=cnh_validade_date,
                        categoria=item.get("CATEGORIA", ""),
                        te_insc=item.get("TE_INSC", ""),
                        te_zona=item.get("TE_ZONA", ""),
                        te_secao=item.get("TE_SEÇÃO", ""),
                        banco=item.get("BANCO", ""),
                        agencia=item.get("AGÊNCIA", ""),
                        conta_corrente=item.get("CONTA_CORRENTE", ""),
                        tel_celular=item.get("TEL_CELULAR", ""),
                        tel_residencia=item.get("TEL_RESIDÊNCIA", ""),
                        endereco=item.get("ENDEREÇO", ""),
                        bairro=item.get("BAIRRO", ""),
                        cep=item.get("CEP", ""),
                        altura=parse_number(item.get("ALTURA")),
                        peso=parse_number(item.get("PESO")),
                        cutis=item.get("CÚTIS", ""),
                        sangue=item.get("SANGUE", ""),
                        sexo=item.get("SEXO", "M"),
                        pai=item.get("PAI", ""),
                        mae=item.get("MÃE", ""),
                        naturalidade=item.get("NATURALIDADE", ""),
                        estado_civil=item.get("ESTADO CIVIL", ""),
                        grau_instrucao=item.get("GRAU_INSTRUÇÃO", ""),
                        curso=item.get("CURSO", ""),
                        habilidades=item.get("HABILIDADES", ""),
                        idioma=item.get("IDIOMA", ""),
                        pasep=item.get("PASEP", ""),
                        ativo=item.get(
                            "ATIVO", True
                        ),  # Definindo como ativo se não houver valor
                    )

            self.stdout.write(
                self.style.SUCCESS(
                    f"Dados importados com sucesso! Total: {len(dados)} registros"
                )
            )

        except FileNotFoundError:
            self.stdout.write(
                self.style.ERROR(f"O arquivo {arquivo_json} não foi encontrado.")
            )
        except json.JSONDecodeError:
            self.stdout.write(
                self.style.ERROR(f"O arquivo {arquivo_json} não é um JSON válido.")
            )
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Ocorreu um erro: {str(e)}"))
