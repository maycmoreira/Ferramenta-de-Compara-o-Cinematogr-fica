import requests
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import time
import warnings
warnings.filterwarnings('ignore')

# Configurações de estilo
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

# Configuração da API
API_KEY = "xxxxxx"
BASE_URL = "http://www.omdbapi.com/"

def search_movies_by_title(title, page=1):
    """Busca filmes por título"""
    try:
        params = {
            'apikey': API_KEY,
            's': title,
            'type': 'movie',
            'page': page
        }
        response = requests.get(BASE_URL, params=params)
        return response.json()
    except Exception as e:
        print(f"Erro ao buscar {title}: {e}")
        return {'Response': 'False'}

def get_movie_details(imdb_id):
    """Obtém detalhes completos de um filme pelo IMDb ID"""
    try:
        params = {
            'apikey': API_KEY,
            'i': imdb_id,
            'plot': 'full'
        }
        response = requests.get(BASE_URL, params=params)
        return response.json()
    except Exception as e:
        print(f"Erro ao obter detalhes {imdb_id}: {e}")
        return {'Response': 'False'}

def search_movies_by_multiple_titles(titles, max_movies=50):
    """Busca múltiplos filmes e coleta dados detalhados"""
    movies_data = []
    
    for title in titles:
        print(f"🎬 Buscando: {title}")
        
        # Busca inicial pelo título
        search_result = search_movies_by_title(title)
        
        if search_result.get('Response') == 'True' and 'Search' in search_result:
            for movie in search_result['Search'][:2]:  # Pega até 2 resultados por título
                if len(movies_data) >= max_movies:
                    break
                    
                # Verifica se já não temos este filme
                existing_titles = [m.get('Title', '') for m in movies_data]
                if movie.get('Title') not in existing_titles:
                    # Busca detalhes completos
                    details = get_movie_details(movie['imdbID'])
                    
                    if details.get('Response') == 'True':
                        movies_data.append(details)
                        print(f"   ✅ Adicionado: {details.get('Title', 'N/A')} ({details.get('Year', 'N/A')})")
                    else:
                        print(f"   ❌ Falha ao obter detalhes para: {movie.get('Title')}")
                
                # Delay para respeitar limites da API
                time.sleep(0.1)
        else:
            print(f"   ❌ Nenhum resultado encontrado para: {title}")
        
        time.sleep(0.2)
    
    return movies_data

def display_movie_options():
    """Exibe opções de filmes populares para o usuário"""
    popular_movies = [
        "The Godfather", "The Dark Knight", "Pulp Fiction", "Fight Club", "Inception",
        "Interstellar", "Parasite", "Forrest Gump", "The Matrix", "Goodfellas",
        "The Shawshank Redemption", "The Lion King", "Spirited Away", "La La Land",
        "Get Out", "Black Panther", "Joker", "Dune", "Everything Everywhere All at Once",
        "Top Gun: Maverick", "Barbie", "Oppenheimer", "Avengers: Endgame", "Titanic",
        "Star Wars", "The Lord of the Rings", "Harry Potter", "Spider-Man", "The Batman"
    ]
    
    print("\n" + "="*60)
    print("🎭 FILMES POPULARES DISPONÍVEIS")
    print("="*60)
    
    for i, movie in enumerate(popular_movies, 1):
        print(f"{i:2d}. {movie}")
    
    return popular_movies

def get_user_movie_choices():
    """Obtém a escolha de filmes do usuário"""
    popular_movies = display_movie_options()
    
    print("\n" + "="*60)
    print("🤔 COMO VOCÊ QUER ESCOLHER OS FILMES?")
    print("="*60)
    print("1. Escolher da lista de filmes populares")
    print("2. Digitar os títulos manualmente")
    print("3. Usar lista pré-definida (recomendado para teste)")
    
    choice = input("\nEscolha uma opção (1-3): ").strip()
    
    if choice == "1":
        return choose_from_popular_list(popular_movies)
    elif choice == "2":
        return enter_manual_titles()
    elif choice == "3":
        return use_predefined_list()
    else:
        print("Opção inválida. Usando lista pré-definida.")
        return use_predefined_list()

def choose_from_popular_list(popular_movies):
    """Permite ao usuário escolher filmes da lista popular"""
    selected_movies = []
    
    print("\nDigite os números dos filmes que deseja analisar (separados por vírgula):")
    print("Exemplo: 1,3,5,7")
    
    try:
        choices = input("Sua escolha: ").strip()
        indices = [int(x.strip()) - 1 for x in choices.split(',')]
        
        for idx in indices:
            if 0 <= idx < len(popular_movies):
                selected_movies.append(popular_movies[idx])
            else:
                print(f"Índice {idx + 1} inválido. Pulando.")
        
        if not selected_movies:
            print("Nenhum filme válido selecionado. Usando lista padrão.")
            selected_movies = popular_movies[:10]
            
    except ValueError:
        print("Entrada inválida. Usando lista padrão.")
        selected_movies = popular_movies[:10]
    
    return selected_movies

def enter_manual_titles():
    """Permite ao usuário digitar os títulos manualmente"""
    print("\nDigite os títulos dos filmes que deseja analisar (um por linha):")
    print("Pressione Enter duas vezes para finalizar")
    
    selected_movies = []
    while True:
        title = input().strip()
        if title == "":
            if selected_movies:
                break
            else:
                print("Digite pelo menos um filme.")
        else:
            selected_movies.append(title)
    
    return selected_movies

def use_predefined_list():
    """Usa uma lista pré-definida para testes"""
    predefined = [
        "The Godfather", "The Dark Knight", "Pulp Fiction", "Fight Club", "Inception",
        "Parasite", "The Shawshank Redemption", "Forrest Gump", "The Matrix", "Interstellar"
    ]
    print(f"\nUsando lista pré-definida: {', '.join(predefined)}")
    return predefined

# 🎯 COLETANDO DADOS BASEADO NA ESCOLHA DO USUÁRIO
print("🎬 ANALISADOR DE FILMES - API OMDb")
print("="*50)

# Obtém a escolha do usuário
selected_movies = get_user_movie_choices()

print(f"\n📋 FILMES SELECIONADOS PARA ANÁLISE:")
for i, movie in enumerate(selected_movies, 1):
    print(f"   {i}. {movie}")

# Confirmação do usuário
confirm = input("\nContinuar com a análise? (s/n): ").strip().lower()
if confirm not in ['s', 'sim', 'y', 'yes']:
    print("Análise cancelada.")
    exit()

print(f"\n🎬 Iniciando coleta de dados para {len(selected_movies)} filmes...")
movies_data = search_movies_by_multiple_titles(selected_movies, max_movies=len(selected_movies) * 2)

if not movies_data:
    print("❌ Nenhum dado foi coletado. Verifique sua conexão ou os títulos dos filmes.")
    exit()

print(f"✅ Coleta concluída! {len(movies_data)} filmes obtidos.")

# 📊 CRIANDO DATAFRAME E LIMPANDO OS DADOS
df = pd.DataFrame(movies_data)

print("\n=== PRIMEIRA VISTA DOS DADOS ===")
print(f"Filmes coletados: {len(df)}")
print("Filmes na análise:")
for i, title in enumerate(df['Title'].values, 1):
    print(f"   {i}. {title}")

# Funções de limpeza (as mesmas do código anterior)
def clean_runtime(runtime):
    if isinstance(runtime, str) and 'min' in runtime:
        return int(runtime.replace(' min', ''))
    return np.nan

def clean_box_office(box_office):
    if isinstance(box_office, str) and box_office != 'N/A':
        return float(box_office.replace('$', '').replace(',', ''))
    return np.nan

def clean_imdb_votes(votes):
    if isinstance(votes, str) and votes != 'N/A':
        return int(votes.replace(',', ''))
    return np.nan

def clean_ratings(ratings_list):
    if isinstance(ratings_list, list):
        for rating in ratings_list:
            if rating['Source'] == 'Rotten Tomatoes':
                return int(rating['Value'].replace('%', ''))
    return np.nan

# Aplicando limpeza
df['Runtime_min'] = df['Runtime'].apply(clean_runtime)
df['BoxOffice_numeric'] = df['BoxOffice'].apply(clean_box_office)
df['imdbVotes_numeric'] = df['imdbVotes'].apply(clean_imdb_votes)
df['RottenTomatoes'] = df['Ratings'].apply(clean_ratings)
df['imdbRating'] = pd.to_numeric(df['imdbRating'], errors='coerce')
df['Metascore'] = pd.to_numeric(df['Metascore'], errors='coerce')
df['Year'] = pd.to_numeric(df['Year'], errors='coerce')

# Criando novas features
df['Decade'] = (df['Year'] // 10) * 10
df['HasAwards'] = df['Awards'].apply(lambda x: 'win' in x.lower() if isinstance(x, str) else False)

print("\n=== ESTATÍSTICAS BÁSICAS ===")
print(f"Período dos filmes: {df['Year'].min()} - {df['Year'].max()}")
print(f"Média IMDb Rating: {df['imdbRating'].mean():.2f}")
print(f"Filmes com dados de bilheteria: {df['BoxOffice_numeric'].notna().sum()}")

# 📈 ANÁLISE COMPARATIVA DOS FILMES ESCOLHIDOS
print("\n" + "="*60)
print("📊 ANÁLISE COMPARATIVA DOS FILMES ESCOLHIDOS")
print("="*60)

# Tabela comparativa
comparison_table = df[['Title', 'Year', 'imdbRating', 'Metascore', 'RottenTomatoes', 'Runtime_min']].copy()
comparison_table = comparison_table.round(2)
print("\n📋 TABELA COMPARATIVA:")
print(comparison_table.to_string(index=False))

# Gráfico de comparação de ratings
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle(f'🎬 Análise Comparativa dos {len(df)} Filmes Escolhidos', fontsize=16, fontweight='bold')

# 1. Comparação de Ratings
if 'imdbRating' in df.columns and not df['imdbRating'].isna().all():
    ratings_comparison = df[['Title', 'imdbRating', 'Metascore', 'RottenTomatoes']].set_index('Title')
    # Normalizar Rotten Tomatoes para escala 0-10
    ratings_comparison['RottenTomatoes'] = ratings_comparison['RottenTomatoes'] / 10
    
    x = np.arange(len(ratings_comparison))
    width = 0.25
    
    for i, column in enumerate(['imdbRating', 'Metascore', 'RottenTomatoes']):
        if column in ratings_comparison.columns and not ratings_comparison[column].isna().all():
            axes[0,0].bar(x + i*width, ratings_comparison[column], width, 
                         label=column, alpha=0.8)
    
    axes[0,0].set_xlabel('Filmes')
    axes[0,0].set_ylabel('Rating')
    axes[0,0].set_title('Comparação de Ratings por Filme', fontweight='bold')
    axes[0,0].set_xticks(x + width)
    axes[0,0].set_xticklabels([title[:15] + "..." if len(title) > 15 else title 
                              for title in ratings_comparison.index], rotation=45)
    axes[0,0].legend()
    axes[0,0].grid(True, alpha=0.3)
else:
    axes[0,0].text(0.5, 0.5, 'Dados de ratings não disponíveis', 
                   ha='center', va='center', transform=axes[0,0].transAxes)
    axes[0,0].set_title('Comparação de Ratings por Filme', fontweight='bold')

# 2. Duração dos filmes
if 'Runtime_min' in df.columns and not df['Runtime_min'].isna().all():
    runtime_data = df[['Title', 'Runtime_min']].set_index('Title').dropna()
    axes[0,1].barh([title[:20] + "..." if len(title) > 20 else title 
                   for title in runtime_data.index], 
                   runtime_data['Runtime_min'], color='lightgreen', alpha=0.7)
    axes[0,1].set_title('Duração dos Filmes (minutos)', fontweight='bold')
    axes[0,1].set_xlabel('Duração (minutos)')
else:
    axes[0,1].text(0.5, 0.5, 'Dados de duração não disponíveis', 
                   ha='center', va='center', transform=axes[0,1].transAxes)
    axes[0,1].set_title('Duração dos Filmes', fontweight='bold')

# 3. Distribuição por ano
if 'Year' in df.columns and not df['Year'].isna().all():
    year_data = df[['Title', 'Year']].set_index('Title')
    axes[1,0].scatter(year_data['Year'], range(len(year_data)), s=100, alpha=0.6)
    axes[1,0].set_yticks(range(len(year_data)))
    axes[1,0].set_yticklabels([title[:15] + "..." if len(title) > 15 else title 
                              for title in year_data.index])
    axes[1,0].set_xlabel('Ano de Lançamento')
    axes[1,0].set_title('Linha do Tempo dos Filmes', fontweight='bold')
    axes[1,0].grid(True, alpha=0.3)
else:
    axes[1,0].text(0.5, 0.5, 'Dados de ano não disponíveis', 
                   ha='center', va='center', transform=axes[1,0].transAxes)
    axes[1,0].set_title('Linha do Tempo dos Filmes', fontweight='bold')

# 4. Popularidade (votos) vs Rating
if 'imdbRating' in df.columns and 'imdbVotes_numeric' in df.columns:
    popularity_data = df[['Title', 'imdbRating', 'imdbVotes_numeric']].dropna()
    if not popularity_data.empty:
        scatter = axes[1,1].scatter(popularity_data['imdbRating'], 
                                   popularity_data['imdbVotes_numeric'],
                                   s=100, alpha=0.6, cmap='viridis')
        axes[1,1].set_xlabel('IMDb Rating')
        axes[1,1].set_ylabel('Número de Votos')
        axes[1,1].set_title('Popularidade vs Qualidade', fontweight='bold')
        axes[1,1].set_yscale('log')
        
        # Adicionar labels para os pontos
        for i, row in popularity_data.iterrows():
            axes[1,1].annotate(row['Title'][:10] + "...", 
                              (row['imdbRating'], row['imdbVotes_numeric']),
                              xytext=(5, 5), textcoords='offset points', fontsize=8)
    else:
        axes[1,1].text(0.5, 0.5, 'Dados insuficientes', 
                       ha='center', va='center', transform=axes[1,1].transAxes)
        axes[1,1].set_title('Popularidade vs Qualidade', fontweight='bold')
else:
    axes[1,1].text(0.5, 0.5, 'Dados não disponíveis', 
                   ha='center', va='center', transform=axes[1,1].transAxes)
    axes[1,1].set_title('Popularidade vs Qualidade', fontweight='bold')

plt.tight_layout()
plt.show()

# 🎭 ANÁLISE DE GÊNEROS DOS FILMES ESCOLHIDOS
from collections import Counter

if 'Genre' in df.columns:
    all_genres = []
    for genre_str in df['Genre'].dropna():
        genres = [g.strip() for g in genre_str.split(',')]
        all_genres.extend(genres)

    genre_counts = Counter(all_genres)
    
    if genre_counts:
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
        
        # Gêneros presentes
        genres_df = pd.DataFrame(genre_counts.most_common(), columns=['Genre', 'Count'])
        ax1.pie(genres_df['Count'], labels=genres_df['Genre'], autopct='%1.1f%%', startangle=90)
        ax1.set_title('Distribuição de Gêneros nos Filmes Escolhidos', fontweight='bold')
        
        # Rating médio por gênero (quando aplicável)
        if len(genres_df) > 1:
            genre_ratings = {}
            for genre in genre_counts:
                genre_movies = df[df['Genre'].str.contains(genre, na=False)]
                if not genre_movies.empty and 'imdbRating' in genre_movies.columns:
                    genre_ratings[genre] = genre_movies['imdbRating'].mean()
            
            if genre_ratings:
                genre_ratings_df = pd.DataFrame(list(genre_ratings.items()), 
                                              columns=['Genre', 'AvgRating']).sort_values('AvgRating')
                ax2.barh(genre_ratings_df['Genre'], genre_ratings_df['AvgRating'], 
                        color='salmon', alpha=0.7)
                ax2.set_title('Rating Médio por Gênero', fontweight='bold')
                ax2.set_xlabel('IMDb Rating Médio')
        
        plt.tight_layout()
        plt.show()

# 🏆 RANKING FINAL DOS FILMES
print("\n" + "="*60)
print("🏆 RANKING FINAL DOS SEUS FILMES")
print("="*60)

# Criar score composto
ranking_df = df[['Title', 'Year', 'imdbRating', 'Metascore', 'RottenTomatoes', 'imdbVotes_numeric']].copy()

# Normalizar ratings
for col in ['imdbRating', 'Metascore', 'RottenTomatoes']:
    if col in ranking_df.columns and not ranking_df[col].isna().all():
        ranking_df[col] = ranking_df[col] / ranking_df[col].max()

# Calcular score composto (média dos ratings normalizados)
rating_cols = [col for col in ['imdbRating', 'Metascore', 'RottenTomatoes'] 
               if col in ranking_df.columns and not ranking_df[col].isna().all()]

if rating_cols:
    ranking_df['CompositeScore'] = ranking_df[rating_cols].mean(axis=1)
    ranking_df = ranking_df.sort_values('CompositeScore', ascending=False)
    
    print("\n📈 RANKING POR SCORE COMPOSTO:")
    for i, (idx, row) in enumerate(ranking_df.iterrows(), 1):
        print(f"{i:2d}. {row['Title']} - Score: {row['CompositeScore']:.3f}")

# 🎯 INSIGHTS PERSONALIZADOS
print("\n" + "="*60)
print("💡 INSIGHTS DA SUA SELEÇÃO")
print("="*60)

if len(df) > 0:
    # Melhor filme por rating
    if 'imdbRating' in df.columns:
        best_movie = df.loc[df['imdbRating'].idxmax()]
        print(f"🎖️  Melhor avaliado: '{best_movie['Title']}' (IMDb: {best_movie['imdbRating']})")
    
    # Filme mais recente
    if 'Year' in df.columns:
        newest_movie = df.loc[df['Year'].idxmax()]
        print(f"🆕 Mais recente: '{newest_movie['Title']}' ({newest_movie['Year']})")
    
    # Filme mais longo
    if 'Runtime_min' in df.columns:
        longest_movie = df.loc[df['Runtime_min'].idxmax()]
        print(f"⏱️  Mais longo: '{longest_movie['Title']}' ({longest_movie['Runtime_min']} min)")
    
    # Diversidade de anos
    if 'Year' in df.columns:
        year_range = df['Year'].max() - df['Year'].min()
        print(f"📅 Período coberto: {year_range} anos")
    
    # Gênero mais comum
    if 'Genre' in df.columns and genre_counts:
        most_common_genre = genre_counts.most_common(1)[0]
        print(f"🎭 Gênero predominante: {most_common_genre[0]} ({most_common_genre[1]} filmes)")

# 💾 SALVANDO OS DADOS
output_filename = f"analise_filmes_personalizada_{datetime.now().strftime('%Y%m%d_%H%M')}.csv"
df.to_csv(output_filename, index=False, encoding='utf-8')
print(f"\n💾 Dados salvos em: '{output_filename}'")

print("\n✅ Análise concluída! Compare os filmes que você escolheu e divirta-se! 🎉")