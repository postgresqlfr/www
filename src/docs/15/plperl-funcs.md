---
title: "45.1. Fonctions et arguments PL/Perl"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plperl.html">PL/Perl  --  Langage de procédures Perl</a></span> » <span class="breadcrumb-node">Fonctions et arguments PL/Perl</span><div class="supported-versions">Supported Versions: <a href="../18/plperl-funcs.html">18</a> / <a href="../17/plperl-funcs.html">17</a> / <a href="../16/plperl-funcs.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="plperl.html" title="Chapitre 45. PL/Perl  --  Langage de procédures Perl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 45. PL/Perl  --  Langage de procédures Perl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plperl.html" title="Chapitre 45. PL/Perl  --  Langage de procédures Perl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/plperl-funcs.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plperl-data.html" title="45.2. Valeurs en PL/Perl">45.2. Valeurs en PL/Perl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 45\.1\. Fonctions et arguments PL/Perl { id="PLPERL-FUNCS" }

<div class="pgContent"><p>
   Pour créer une fonction dans le langage PL/Perl, utilisez la syntaxe
   standard <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a> :
   </p></div>

```sql
CREATE FUNCTION nom_fonction (types-arguments) RETURNS
type-retour
-- attributs de fonction
AS $$
    # Corps de la fonction PL/Perl
$$ LANGUAGE plperl;
   
```

<div class="pgContent"><p>
   Le corps de la fonction est du code Perl normal. En fait, le code
   supplémentaire PL/Perl l'emballe dans une sous-routine Perl. Une fonction
   PL/Perl est appelée dans un contexte scalaire, il ne peut donc pas retourner
   une liste. Vous pouvez retourner des valeurs non scalaire par référence comme
   indiqué ci-dessous.
  </p><p>
   Dans une procédure PL/Perl, toute valeur de retour du code Perl est
   ignorée.
  </p><p>
   PL/Perl peut aussi être utilisé au sein de blocs de procédures anonymes avec
   l'ordre <a class="xref" href="sql-do.html" title="DO"><span class="refentrytitle">DO</span></a> :

   </p></div>

```sql
DO $$
    # PL/Perl code
$$ LANGUAGE plperl;
   
```

<div class="pgContent"><p>

   Un bloc de procédure anonyme ne prend pas d'arguments et toute valeur
   retournée est ignorée. Ceci, mis à part, il se comporte comme une fonction
   classique.
  </p><div class="note"><h3 class="title">Note</h3><p>
    L'utilisation de sous-routines nommées est dangereux en Perl, spécialement
    si elles font références à des variables lexicales dans la partie
    englobante. Comme une fonction PL/Perl est englobée dans une sous-routine,
    toute sous-routine nommée que vous y créez
    sera englobée. En général, il est bien plus sûr de créer des sous-routines anonymes
    que vous appellerez via un coderef. Pour de plus amples détails, voir
    les entrées <code class="literal">Variable "%s" will not stay shared</code> et
    <code class="literal">Variable "%s" is not available</code> dans le manuel
    <span class="citerefentry"><span class="refentrytitle">perldiag</span></span>, ou
    recherchez <span class="quote">« <span class="quote">perl nested named subroutine</span> »</span> sur internet.
   </p></div><p>
   La syntaxe de la commande <code class="command">CREATE FUNCTION</code> requiert que le
   corps de la fonction soit écrit comme une constante de type chaîne. Il est
   habituellement plus agréable d'utiliser les guillemets dollar (voir la <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-DOLLAR-QUOTING" title="4.1.2.4. Constantes de chaînes avec guillemet dollar">Section 4.1.2.4</a>) pour cette constante. Si vous
   choisissez d'utiliser la syntaxe d'échappement des chaînes <code class="literal">E''</code>,
   vous devez doubler les marques de guillemets simples (<code class="literal">'</code>)
   et les antislashs (<code class="literal">\</code>) utilisés dans le corps de la
   fonction (voir la <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-STRINGS" title="4.1.2.1. Constantes de chaînes">Section 4.1.2.1</a>).
  </p><p>
   Les arguments et les résultats sont manipulés comme dans n'importe quelle
   routine Perl : les arguments sont passés au tableau
   <code class="varname">@_</code> et une valeur de retour
   est indiquée par <code class="literal">return</code> ou par la dernière expression
   évaluée dans la fonction.
  </p><p>
   Par exemple, une fonction retournant le plus grand de deux entiers
   peut être définie comme suit :

   </p></div>

```sql
CREATE FUNCTION perl_max (integer, integer) RETURNS integer AS $$
    if ($_[0] > $_[1]) { return $_[0]; }
    return $_[1];
$$ LANGUAGE plperl;
   
```

<div class="pgContent"><p>
  </p><div class="note"><h3 class="title">Note</h3><p>
    Les arguments seront convertis de l'encodage de la base de données en
    UTF-8 pour être utilisé par PL/perl, puis converti de l'UTF-8 vers
    l'encodage de la base.
   </p></div><p>
   Si une valeur NULL en SQL<a id="id-1.8.10.9.10.1" class="indexterm"></a> est passée à une fonction,
   cet argument apparaîtra comme <span class="quote">« <span class="quote">undefined</span> »</span> en Perl. La
   fonction définie ci-dessus ne se comportera pas correctement avec des
   arguments NULL (en fait, tout se passera comme s'ils avaient été des zéros).
   Nous aurions pu ajouter <code class="literal">STRICT</code> à la définition de la fonction
   pour forcer <span class="productname">PostgreSQL</span> à faire quelque chose de
   plus raisonnable : si une valeur NULL est passée en argument, la
   fonction ne sera pas du tout appelée mais retournera automatiquement un
   résultat NULL. D'une autre façon, nous aurions pu vérifier dans le corps de
   la fonction la présence d'arguments NULL. Par exemple, supposons que nous
   voulions que <code class="function">perl_max</code> avec un argument NULL et un autre
   non NULL retourne une valeur non NULL plutôt qu'une valeur NULL, on aurait
   écrit :

   </p></div>

```sql
CREATE FUNCTION perl_max (integer, integer) RETURNS integer AS $$
    my ($x, $y) = @_;
    if (not defined $x) {
        return undef if not defined $y;
        return $y;
    }
    return $x if not defined $y;
    return $x if $x > $y;
    return $y;
$$ LANGUAGE plperl;
   
```

<div class="pgContent"><p>
   Comme le montre l'exemple ci-dessus, passer une valeur NULL en SQL
   à une fonction en PL/Perl retourne une valeur non définie. Et ceci,
   que la fonction soit déclarée stricte ou non.
  </p><p>
   Dans un argument de fonction, tout ce qui n'est pas une référence est une
   chaîne qui est dans la représentation texte externe standard de
   <span class="productname">PostgreSQL</span> pour ce type de données. Dans le cas
   de types numériques ou texte, Perl fera ce qu'il faut et le programmeur
   n'aura pas à s'en soucier. Néanmoins, dans d'autres cas, l'argument aura
   besoin d'être converti dans une forme qui est plus utilisable que Perl.
   Par exemple, la fonction <code class="function">decode_bytea</code> peut-être utilisée
   pour convertir un argument de type
   <code class="type">bytea</code> en données binaires non échappées.
  </p><p>
   De façon similaire, les valeurs renvoyées à
   <span class="productname">PostgreSQL</span> doivent être dans le format textuel.
   Par exemple,
   la fonction <code class="function">encode_bytea</code> peut être utilisée
   pour échapper des données binaires en retournant une valeur de type <code class="type">bytea</code>.
  </p><p>
   Un cas particulièrement important concerne les valeurs booléennes. Comme
   indiqué à l'instant, le comportement par défaut des valeurs de type
   <code class="type">bool</code> est qu'elles sont passées en tant que text à
   l'interpréteur Perl, donc soit <code class="literal">'t'</code> soit
   <code class="literal">'f'</code>. Ceci est problématique parce que Perl ne traite pas
   <code class="literal">'f'</code> comme un false ! Il est possible d'améliorer
   les choses en utilisant une <span class="quote">« <span class="quote">transformation</span> »</span> (voir <a class="xref" href="sql-createtransform.html" title="CREATE TRANSFORM"><span class="refentrytitle">CREATE TRANSFORM</span></a>). Des transformations intéressantes sont
   fournies par l'extension <code class="filename">bool_plperl</code>. Pour l'utiliser,
   installez l'extension :
   </p></div>

```sql
CREATE EXTENSION bool_plperl;  -- or bool_plperlu for PL/PerlU
   
```

<div class="pgContent"><p>
   Puis utilisez l'attribut de fonction <code class="literal">TRANSFORM</code> pour une
   fonction PL/Perl qui prend ou renvoie une donnée de type <code class="type">bool</code>,
   par exemple :
   </p></div>

```sql
CREATE FUNCTION perl_and(bool, bool) RETURNS bool
TRANSFORM FOR TYPE bool
AS $$
  my ($a, $b) = @_;
  return $a && $b;
$$ LANGUAGE plperl;
   
```

<div class="pgContent"><p>
   Quand cette transformation est appliquée, les arguments <code class="type">bool</code>
   seront vues par Perl comme valant <code class="literal">1</code> ou vide, soit des
   valeurs true ou false propres. Si le résultat de la fonction renvoie le
   type <code class="type">bool</code>, il sera true ou false suivant comment Perl évaluera
   la valeur retournée. Des transformations similaires sont aussi réalisées
   pour les arguments de requêtes de type booléen et les résultats des
   requêtes SPI réalisées à l'intérieur de la fonction (<a class="xref" href="plperl-builtins.html#PLPERL-DATABASE" title="45.3.1. Accès à la base de données depuis PL/Perl">Section 45.3.1</a>).
  </p><p>
   Perl peut renvoyer des tableaux <span class="productname">PostgreSQL</span>
   comme référence à des tableaux Perl. Voici un exemple :

   </p></div>

```sql
CREATE OR REPLACE function renvoit_tableau()
RETURNS text[][] AS $$
    return [['a"b','c,d'],['e\\f','g']];
$$ LANGUAGE plperl;

select renvoit_tableau();
   
```

<div class="pgContent"><p>
  </p><p>
   Perl utilise les tableaux <span class="productname">PostgreSQL</span> comme des
   objets <code class="type">PostgreSQL::InServer::ARRAY</code>. Cet objet sera traité comme une référence
   de tableau ou comme une chaîne, permettant une compatibilité ascendante avec
   le code Perl écrit pour les versions de <span class="productname">PostgreSQL</span>
   antérieures à la 9.1. Par exemple :

   </p></div>

```sql
CREATE OR REPLACE FUNCTION concat_array_elements(text[]) RETURNS TEXT AS $$
    my $arg = shift;
    my $result = "";
    return undef if (!defined $arg);

    # en tant que référence de tableau
    for (@$arg) {
        $result .= $_;
    }

    # en tant que chaîne
    $result .= $arg;

    return $result;
$$ LANGUAGE plperl;

SELECT concat_array_elements(ARRAY['PL','/','Perl']);
   
```

<div class="pgContent"><p>

   </p><div class="note"><h3 class="title">Note</h3><p>
     Les tableaux multi-dimensionnels sont représentés comme des références à
     des tableaux de reférence et de moindre dimension, d'une façon connue de
     chaque développeur Perl.
    </p></div><p>
  </p><p>
   Les arguments de type composite sont passés à la fonction en tant que
   références d'un tableau de découpage, les clés du tableau de découpage étant
   les noms des attributs du type composé. Voici un exemple :

   </p></div>

```sql
CREATE TABLE employe (
    nom text,
    basesalaire integer,
    bonus integer
);

CREATE FUNCTION empcomp(employe) RETURNS integer AS $$
    my ($emp) = @_;
    return $emp->{basesalaire} + $emp->{bonus};
$$ LANGUAGE plperl;

SELECT nom, empcomp(employe.*) FROM employe;
   
```

<div class="pgContent"><p>
  </p><p>
   Une fonction PL/Perl peut renvoyer un résultat de type composite en utilisant
   la même approche : renvoyer une référence à un hachage qui a les
   attributs requis. Par exemple 

   </p></div>

```sql
      CREATE TYPE testligneperl AS (f1 integer, f2 text, f3 text);

      CREATE OR REPLACE FUNCTION perl_ligne() RETURNS test_ligne_perl AS $$
      return {f2 => 'hello', f1 => 1, f3 => 'world'};
      $$ LANGUAGE plperl;

      SELECT * FROM perl_row();
   
```

<div class="pgContent"><p>

   Toute colonne dans le type de données déclaré du résultat qui n'est pas
   présente dans le hachage sera renvoyée NULL.
  </p><p>
   De façon similaire, les arguments en sortie des procédures peuvent être
   renvoyés sous la format d'une référence hash :

   </p></div>

```sql
CREATE PROCEDURE perl_triple(INOUT a integer, INOUT b integer) AS $$
    my ($a, $b) = @_;
    return {a => $a * 3, b => $b * 3};
$$ LANGUAGE plperl;

CALL perl_triple(5, 10);
   
```

<div class="pgContent"><p>
  </p><p>
   Les fonctions PL/Perl peuvent aussi renvoyer des ensembles de types
   scalaires ou composites. Habituellement, vous voulez renvoyer une ligne à
   la fois, à la fois pour améliorer le temps de démarrage et pour éviter
   d'allonger la queue de l'ensemble des résultats en mémoire. Vous pouvez
   faire ceci avec <code class="function">return_next</code> comme indiqué ci-dessous.
   Notez qu'après le dernier <code class="function">return_next</code>, vous devez
   placer soit <code class="literal">return</code> soit (encore mieux) <code class="literal">return
    undef</code>.

   </p></div>

```sql
CREATE OR REPLACE FUNCTION perl_set_int(int)
RETURNS SETOF INTEGER AS $$
    foreach (0..$_[0]) {
        return_next($_);
    }
    return undef;
$$ LANGUAGE plperl;

SELECT * FROM perl_set_int(5);

CREATE OR REPLACE FUNCTION perl_set()
RETURNS SETOF test_ligne_perl AS $$
    return_next({ f1 => 1, f2 => 'Hello', f3 => 'World' });
    return_next({ f1 => 2, f2 => 'Hello', f3 => 'PostgreSQL' });
    return_next({ f1 => 3, f2 => 'Hello', f3 => 'PL/Perl' });
    return undef;
$$ LANGUAGE plperl;
   
```

<div class="pgContent"><p>

   Pour les petits ensembles de résultats, vous pouvez renvoyer une référence
   à un tableau contenant soit des scalaires, soit des références à des
   tableaux soit des références à des hachages de types simples, de types
   tableaux ou de types composites. Voici quelques exemples simples pour
   renvoyer l'ensemble complet du résultant en tant que référence de
   tableau :

   </p></div>

```sql
CREATE OR REPLACE FUNCTION perl_set_int(int) RETURNS SETOF INTEGER AS $$
      return [0..$_[0]];
$$ LANGUAGE plperl;

SELECT * FROM perl_set_int(5);

CREATE OR REPLACE FUNCTION perl_set() RETURNS SETOF testligneperl AS $$
return [
      { f1 => 1, f2 => 'Bonjour', f3 => 'Monde' },
      { f1 => 2, f2 => 'Bonjour', f3 => 'PostgreSQL' },
      { f1 => 3, f2 => 'Bonjour', f3 => 'PL/Perl' }
      ];
$$  LANGUAGE plperl;

SELECT * FROM perl_set();
```

<div class="pgContent"><p>

  </p><p>
   Si vous souhaitez utiliser le pragma <code class="literal">strict</code> dans votre code,
   vous avez plusieurs options. Pour une utilisation temporaire globale vous pouvez positionner (<code class="command">SET</code>)
   <code class="literal">plperl.use_strict</code> à « true ». Ce paramètre affectera les
   compilations suivantes de fonctions <span class="application">PL/Perl</span>, mais
   pas les fonctions déjà compilées dans la session en cours.
   Pour une utilisation globale permanente, vous pouvez positionner <code class="literal">plperl.use_strict</code>
   à « true » dans le fichier <code class="filename">postgresql.conf</code>.
  </p><p>
   Pour une utilisation permanente dans des fonctions spécifiques, vous pouvez simplement placer:
</p><pre class="programlisting">use strict;
   </pre><p>
   en haut du corps de la fonction.
  </p><p>
   Le pragma <code class="literal">feature</code> est aussi disponible avec <code class="function">use</code> si votre version de Perl est 5.10.0 ou supérieur.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="plperl.html" title="Chapitre 45. PL/Perl  --  Langage de procédures Perl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 45. PL/Perl  --  Langage de procédures Perl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plperl.html" title="Chapitre 45. PL/Perl  --  Langage de procédures Perl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/plperl-funcs.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plperl-data.html" title="45.2. Valeurs en PL/Perl">45.2. Valeurs en PL/Perl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/plperl-funcs.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/plperl.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
