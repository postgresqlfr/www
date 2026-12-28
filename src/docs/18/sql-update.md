---
title: "UPDATE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">UPDATE</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-update.html">17</a> / <a href="../16/sql-update.html">16</a> / <a href="../15/sql-update.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-unlisten.html" title="UNLISTEN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> UNLISTEN</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-update.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-vacuum.html" title="VACUUM">VACUUM <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-UPDATE"></a><div class="titlepage"></div><a id="id-1.9.3.183.1" class="indexterm"></a></div>

## <span class="refentrytitle">UPDATE</span>

<div class="pgContent"><p>UPDATE — mettre à jour les lignes d'une table</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">[ WITH [ RECURSIVE ] <em class="replaceable"><code>requête_with</code></em> [, ...] ]
UPDATE [ ONLY ] <em class="replaceable"><code>nom_table</code></em> [ * ] [ [ AS ] <em class="replaceable"><code>alias</code></em> ]
    SET { <em class="replaceable"><code>nom_colonne</code></em> = { <em class="replaceable"><code>expression</code></em> | DEFAULT } |
          ( <em class="replaceable"><code>nom_colonne</code></em> [, ...] ) = [ ROW ] ( { <em class="replaceable"><code>expression</code></em> | DEFAULT } [, ...] ) |
          ( <em class="replaceable"><code>nom_colonne</code></em> [, ...] ) = ( <em class="replaceable"><code>sous-SELECT</code></em> )
        } [, ...]
    [ FROM <em class="replaceable"><code>element_from</code></em> [, ...] ]
    [ WHERE <em class="replaceable"><code>condition</code></em> | WHERE CURRENT OF <em class="replaceable"><code>nom_curseur</code></em> ]
    [ RETURNING [ WITH ( { OLD | NEW } AS <em class="replaceable"><code>alias_sortie</code></em> [, ...] ) ]
                { * | <em class="replaceable"><code>expression_sortie</code></em> [ [ AS ] <em class="replaceable"><code>nom_sortie</code></em> ] } [, ...] ]
  </pre></div>

## Description { id="id-1.9.3.183.5" }

<div class="pgContent"><p>
   <code class="command">UPDATE</code> modifie les valeurs des colonnes spécifiées pour
   toutes les lignes qui satisfont la condition. Seules les colonnes à
   modifier doivent être mentionnées dans la clause
   <code class="literal">SET</code> ; les autres colonnes conservent leur
   valeur.
  </p><p>
   Il existe deux façons de modifier le contenu d'une table à partir d'informations
   contenues dans d'autres tables de la base de données : à l'aide de
   sous-requêtes ou en spécifiant des tables supplémentaires dans la clause
   <code class="literal">FROM</code>. Le contexte permet de décider de la technique la plus appropriée.
  </p><p>
   La clause <code class="literal">RETURNING</code> optionnelle fait que
   <code class="command">UPDATE</code> calcule et renvoie le(s) valeur(s) basée(s) sur
   chaque ligne en cours de mise à jour. Toute expression utilisant les
   colonnes de la table et/ou les colonnes d'autres tables mentionnées
   dans <code class="literal">FROM</code> peut être calculée.
   Par défaut, les nouvelles valeurs (après mise à jour) des colonnes de la
   table sont utilisées, mais il est aussi possible de demander les anciennes
   valeurs (avant mise à jour). La syntaxe de la liste
   <code class="literal">RETURNING</code> est identique à celle de la commande
   <code class="command">SELECT</code>.
  </p><p>
   L'utilisateur doit posséder le droit <code class="literal">UPDATE</code> sur la table,
   ou au moins sur les colonnes listées pour la mise à jour. Vous devez aussi
   avoir le droit <code class="literal">SELECT</code> sur toutes les colonnes dont les
   valeurs sont lues dans les
   <em class="replaceable"><code>expression</code></em>s ou
   <em class="replaceable"><code>condition</code></em>.
  </p></div>

## Paramètres { id="id-1.9.3.183.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>requête_with</code></em></span></dt><dd><p>
      La clause <code class="literal">WITH</code> vous permet de spécifier une ou
      plusieurs sous-requêtes qui peuvent être référencées par nom dans la
      requête<code class="command">UPDATE</code>. Voir <a class="xref" href="queries-with.html" title="7.8. Requêtes WITH (Common Table Expressions)">Section 7.8</a> et
      <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a> pour les détails.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Le nom de la table à mettre à jour (éventuellement qualifié du nom du
      schéma). Si <code class="literal">ONLY</code> est indiqué avant le nom de la table,
      les lignes modifiées ne concernent que la table nommée. Si
      <code class="literal">ONLY</code> n'est pas indiquée, les lignes modifiées font
      partie de la table nommée et de ses tables filles. En option,
      <code class="literal">*</code> peut être ajouté après le nom de la table pour
      indiquer explicitement que les tables filles doivent être inclues.
     </p></dd><dt><span class="term"><em class="replaceable"><code>alias</code></em></span></dt><dd><p>
      Un nom de substitution pour la table cible. Quand un alias est fourni,
      il cache complètement le nom réel de la table. Par exemple, avec
      <code class="literal">UPDATE foo AS f</code>, le reste de l'instruction
      <code class="command">UPDATE</code> doit référencer la table avec
      <code class="literal">f</code> et non plus <code class="literal">foo</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_colonne</code></em></span></dt><dd><p>
      Le nom d'une colonne dans <em class="replaceable"><code>nom_table</code></em>.
      Le nom de la colonne peut être qualifié avec un nom de sous-champ ou un
      indice de tableau, si nécessaire. Ne pas inclure le nom de la table dans
      la spécification d'une colonne cible  --  par exemple,
      <code class="literal">UPDATE nom_table SET nom_table.col = 1</code> est invalide.
     </p></dd><dt><span class="term"><em class="replaceable"><code>expression</code></em></span></dt><dd><p>
      Une expression à affecter à la colonne. L'expression peut utiliser
      les anciennes valeurs de cette colonne et d'autres colonnes de la table.
     </p></dd><dt><span class="term"><code class="literal">DEFAULT</code></span></dt><dd><p>
      Réinitialise la colonne à sa valeur par défaut (qui vaut NULL si aucune
      expression par défaut ne lui a été affectée). Une colonne d'identité
      sera configurée à une nouvelle valeur générée par la séquence associée.
      Pour une colonne générée, spécifier ceci est permis mais ne fait que
      surligner le comportement normal du calcul de la colonne à partir de
      l'expression.
     </p></dd><dt><span class="term"><em class="replaceable"><code>sous-SELECT</code></em></span></dt><dd><p>
      Une sous-requête <code class="literal">SELECT</code> qui produit autant de
      colonnes en sortie que de colonnes comprises dans la liste entre
      parenthèses la précédant. La sous-requête doit ne renvoyer qu'une seule
      ligne lors de son exécution. Si elle renvoie une seule ligne, les
      valeurs des colonnes du résultat sont affectées aux colonnes cibles. Si
      elle ne renvoie aucune ligne, des valeurs NULL sont affectées aux
      colonnes cibles. La sous-requête peut faire référence aux anciennes
      valeurs de la ligne en cours de mise à jour.
     </p></dd><dt><span class="term"><em class="replaceable"><code>eelment_from</code></em></span></dt><dd><p>
      Une expression de table, qui permet aux colonnes des autres tables
      d'apparaître dans la condition <code class="literal">WHERE</code> et dans les
      expressions de mise à jour. Cela utilise la même syntaxe que le <a class="link" href="sql-select.html#SQL-FROM" title="Clause FROM"><code class="literal">FROM</code></a> d'une instruction
      <code class="command">SELECT</code> ; par exemple, un alias peut être indiqué
      pour le nom de la table. Ne répétez pas la table cible dans un
      <em class="replaceable"><code>element_from</code></em>, sauf si vous souhaitez faire un
      jointure sur elle-même (auquel cas elle doit apparaitre avec un alias
      dans <em class="replaceable"><code>element_from</code></em>).
     </p></dd><dt><span class="term"><em class="replaceable"><code>condition</code></em></span></dt><dd><p>
      Une expression qui renvoie une valeur de type <code class="type">boolean</code>.
      Seules les lignes pour lesquelles cette expression renvoie
      <code class="literal">true</code> sont mises à jour.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_curseur</code></em></span></dt><dd><p>
      Le nom du curseur à utiliser dans une condition <code class="literal">WHERE CURRENT
       OF</code>. La ligne à mettre à jour est la dernière récupérée à
      partir de ce curseur. Le curseur doit être une requête sans regroupement
      sur la table cible de l'<code class="command">UPDATE</code>.
      Notez que <code class="literal">WHERE CURRENT OF</code> ne peut pas être
      spécifié avec une condition booléenne. Voir
      <a class="xref" href="sql-declare.html" title="DECLARE"><span class="refentrytitle">DECLARE</span></a> pour plus
      d'informations sur l'utilisation des curseurs avec
      <code class="literal">WHERE CURRENT OF</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>alias_sortie</code></em></span></dt><dd><p>
      Un nom de substitut optionnel pour les lignes <code class="literal">OLD</code> ou
      <code class="literal">NEW</code> dans la liste <code class="literal">RETURNING</code>.
     </p><p>
      Par défaut, les anciennes valeurs de la table cible peuvent être renvoyées
      en écrivant <code class="literal">OLD.<em class="replaceable"><code>nom_colonne</code></em></code> ou
      <code class="literal">OLD.*</code>, et les nouvelles valeurs peuvent être renvoyées
      en écrivant <code class="literal">NEW.<em class="replaceable"><code>nom_colonne</code></em></code> ou
      <code class="literal">NEW.*</code>. Quand un alias est fourni, ces noms sont cachés
      et les anciennes et nouvelles lignes doivent être désignées en utilisant
      l'alias. Par exemple, <code class="literal">RETURNING WITH (OLD AS o, NEW AS n) o.*,
      n.*</code>.
     </p><p>
      Un nom de colonne ou <code class="literal">*</code> peut être qualifié en utilisant
      <code class="literal">OLD</code> ou <code class="literal">NEW</code>, ou le
      <em class="replaceable"><code>alias_sortie</code></em> correspondant à
      <code class="literal">OLD</code> ou <code class="literal">NEW</code>, pour que les anciennes
      ou nouvelles valeurs soient renvoyées. Un nom de colonne non qualifié ou
      <code class="literal">*</code>, ou un nom de colonne ou <code class="literal">*</code> qualifié
      en utilisant le nom de la table cible renverra les nouvelles valeurs.
     </p></dd><dt><span class="term"><em class="replaceable"><code>expression_sortie</code></em></span></dt><dd><p>
      Une expression à calculer et renvoyée par la commande <code class="command">UPDATE</code>
      après chaque mise à jour de ligne. L'expression peut utiliser tout nom de
      colonne de la table nommée <em class="replaceable"><code>nom_table</code></em> ou des
      tables listées dans le <code class="literal">FROM</code>.
      Indiquez <code class="literal">*</code> pour que toutes les colonnes soient renvoyées.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_sortie</code></em></span></dt><dd><p>
      Un nom à utiliser pour une colonne renvoyée.
     </p></dd></dl></div></div>

## Sorties { id="id-1.9.3.183.7" }

<div class="pgContent"><p>
   En cas de succès, une commande <code class="command">UPDATE</code> renvoie un message
   de la forme
   </p><pre class="screen">UPDATE <em class="replaceable"><code>total</code></em>
   </pre><p>
   <em class="replaceable"><code>total</code></em> est le nombre de
   lignes mises à jour, en incluant les lignes qui correspondent au filtre mais
   dont la valeur des colonnes ne change pas. Notez que le nombre peut
   être inférieur au nombre de lignes filtrées par la
   <em class="replaceable"><code>condition</code></em> quand certaines
   mises à jour sont supprimées par un trigger <code class="literal">BEFORE UPDATE</code>.
   S'il vaut 0, aucune ligne n'a été mise à jour par cette requête
   (ce qui n'est pas considéré comme une erreur).
  </p></div>

## Notes { id="id-1.9.3.183.8" }

<div class="pgContent"><p>
   Lorsqu'une clause <code class="literal">FROM</code> est précisée, la table cible est jointe
   aux tables mentionnées dans <em class="replaceable"><code>element_from</code></em>, et chaque
   ligne en sortie de la jointure représente une opération de mise à jour pour
   la table cible. Lors de l'utilisation de <code class="literal">FROM</code>, il faut s'assurer
   que la jointure produit au plus une ligne en sortie par
   ligne à modifier. En d'autres termes, une ligne cible ne doit pas être
   jointe à plus d'une ligne des autres tables. Le cas échéant,
   seule une ligne de jointure est utilisée pour mettre à jour la
   ligne cible, mais il n'est pas possible de prédire laquelle.
  </p><p>
   À cause de ce manque de déterminisme, il est plus sûr de ne référencer
   les autres tables qu'à l'intérieur de sous-requêtes. Même si c'est plus
   difficile à lire et souvent plus lent que l'utilisation d'une jointure.
  </p><p>
   Dans le cas d'une table partitionnée, mettre à jour une ligne pourrait faire
   qu'elle ne satisfait plus la contrainte de partitionnement de la partition
   contenante. Dans ce cas, s'il existe une autre partition dans l'arbre de
   partition pour laquelle cette ligne satisfait sa contrainte de
   partitionnement, alors la ligne est déplacée dans cette partition. Si une
   telle partition n'existe pas, une erreur sera levée. Dans les faits, un
   mouvement de ligne est en fait une opération <code class="command">DELETE</code> suivi
   d'un <code class="command">INSERT</code>.
  </p><p>
   Il est possible qu'une commande <code class="command">UPDATE</code> ou
   <code class="command">DELETE</code> en concurrence sur la ligne en déplacement
   obtienne une erreur d'échec de sérialisation. Supposons que la session 1
   réalise un <code class="command">UPDATE</code> sur une clé de partitionnement alors
   que la session 2, pour laquelle cette ligne est visible, réalise un
   <code class="command">UPDATE</code> ou un <code class="command">DELETE</code> sur cette ligne.
   Dans ce cas, l'opération <code class="command">UPDATE</code> ou
   <code class="command">DELETE</code> de la session 2 détectera le déplacement de ligne
   et renverra une erreur d'échec de sérialisation (qui renvoie toujours le
   code SQLSTATE '40001'). Les applications pourraient souhaiter tenter de
   nouveau la transaction si cela arrive. Dans le cas inhabituel où la table
   n'est pas partitionné ou qu'il n'y a pas de mouvement de ligne, la session
   2 aura identifié la ligne nouvellement mise à jour et continué l'opération
   <code class="command">UPDATE</code>/<code class="command">DELETE</code> sur cette nouvelle
   version de ligne.
  </p><p>
   Notez que, bien que les lignes puissent être déplacées des partitions
   locales vers une partition distante (fournie par le foreign data wrapper
   qui supporte le déplacement de lignes), elles ne peuvent pas être déplacées
   d'une partition distante vers une autre partition.
  </p><p>
   Une tentative de déplacer une ligne d'une partition à une autre échouera
   si une clé étrangère référence directement un ancêtre de la partition source
   qui n'est pas le même que l'ancêtre mentionné dans la requête
   <code class="command">UPDATE</code>.
  </p><p>
   Si la commande <code class="command">UPDATE</code> contient une clause
   <code class="literal">RETURNING</code>, le résultat sera similaire à celui d'une
   instruction <code class="command">SELECT</code> contenant les colonnes et les valeurs
   définies dans la liste <code class="literal">RETURNING</code>, à partir de la liste
   des lignes mises à jour par la commande, comme la
   possibilité d'utiliser la clause <code class="literal">WITH</code> avec la commande
   <code class="command">UPDATE</code>.
  </p></div>

## Exemples { id="id-1.9.3.183.9" }

<div class="pgContent"><p>
   Changer le mot <code class="literal">Drame</code> en <code class="literal">Dramatique</code> dans la colonne
   <code class="structfield">genre</code> de la table <code class="structname">films</code> :

   </p></div>

```sql
UPDATE films SET genre = 'Dramatique' WHERE genre = 'Drame';
   
```

<div class="pgContent"><p>
  </p><p>
   Ajuster les entrées de température et réinitialiser la précipitation à sa
   valeur par défaut dans une ligne de la table
   <code class="structname">temps</code> :

   </p></div>

```sql
UPDATE temps SET temp_basse = temp_basse+1, temp_haute = temp_basse+15, prcp = DEFAULT
  WHERE ville = 'San Francisco' AND date = '2005-07-03';
   
```

<div class="pgContent"><p>
  </p><p>
   Réaliser la même opération et renvoyer les lignes mises à jour, et l'ancienne
   valeur des précipitations :

   </p></div>

```sql
UPDATE temps SET temp_basse = temp_basse+1, temp_haute = temp_basse+15, prcp = DEFAULT
  WHERE ville = 'San Francisco' AND date = '2003-07-03'
  RETURNING temp_basse, temp_haute, prcp;
   
```

<div class="pgContent"><p>
  </p><p>
   Utiliser une autre syntaxe pour faire la même mise à jour :
   </p></div>

```sql
UPDATE temps SET (temp_basse, temp_haute, prcp) = (temp_basse+1, temp_basse+15, DEFAULT)
  WHERE ville = 'San Francisco' AND date = '2003-07-03';
   
```

<div class="pgContent"><p>
  </p><p>
   Incrémenter le total des ventes de la personne qui gère le compte d'Acme
   Corporation, à l'aide de la clause <code class="literal">FROM</code> :
   </p></div>

```sql
UPDATE employes SET total_ventes = total_ventes + 1 FROM comptes
  WHERE compte.nom = 'Acme Corporation'
  AND employes.id = compte.vendeur;
   
```

<div class="pgContent"><p>
  </p><p>
   Réaliser la même opération en utilisant une sous-requête dans la clause
   <code class="literal">WHERE</code> :
   </p></div>

```sql
UPDATE employes SET total_ventes = total_ventes + 1 WHERE id =
  (SELECT vendeur FROM comptes WHERE nom = 'Acme Corporation');
   
```

<div class="pgContent"><p>
  </p><p>
   Mettre à jour les noms du contat dans la table comptes pour correspondre au
   vendeur actuellement affecté :
   </p></div>

```sql
UPDATE comptes SET (prenom_compte, nom_compte) =
    (SELECT prenom, nom FROM vendeurs
     WHERE vendeurs.id = comptes.id_vendeur);
   
```

<div class="pgContent"><p>
   Un résultat similaire peut être obtenu avec une jointure :
   </p></div>

```sql
UPDATE comptes SET prenom_contact = prenom,
                    nom_contact = nom
  FROM vendeurs WHERE vendeurs.id = comptes.id_vendeur;
   
```

<div class="pgContent"><p>
   Néanmoins, la deuxième requête pourrait donner des résultats inattendus si
   <code class="structname">vendeurs</code>.<code class="structfield">id</code> n'est pas
   une clé unique alors que la première requête garantie la levée d'une erreur
   si plusieurs <code class="structfield">id</code> correspondent. De plus, s'il n'y
   a pas de correspondance pour un certain
   <code class="structname">comptes</code>.<code class="structfield">id_vendeur</code>, la
   première requête configurera les champs correspondants à NULL alors que la
   deuxième requête ne mettra pas du tout la ligne à jour.
  </p><p>
   Mettre à jour les statistiques dans une table de résumé pour correspondre
   aux données actuelles :
   </p></div>

```sql
UPDATE resumes s SET (somme_x, somme_y, moyenne_x, moyenne_y) =
    (SELECT sum(x), sum(y), avg(x), avg(y) FROM donnees d
     WHERE d.id_groupe = s.id_groupe);
   
```

<div class="pgContent"><p>
  </p><p>
   Tenter d'insérer un nouvel élément dans le stock avec sa quantité. Si
   l'élément existe déjà, mettre à jour le total du stock de l'élément.
   Les points de sauvegarde sont utilisés pour ne pas avoir à annuler
   l'intégralité de la transaction en cas d'erreur :
   </p></div>

```sql
BEGIN;
-- autres opérations
SAVEPOINT sp1;
INSERT INTO vins VALUES('Chateau Lafite 2003', '24');
-- A supposer que l'instruction ci-dessus échoue du fait d'une violation de clé
-- unique, les commandes suivantes sont exécutées :
ROLLBACK TO sp1;
UPDATE vins SET stock = stock + 24 WHERE nomvin = 'Chateau Lafite 2003';
-- continuer avec les autres opérations, et finir
COMMIT;
   
```

<div class="pgContent"><p>
  </p><p>
   Modifier la colonne <code class="structfield">genre</code> de la table
   <code class="structname">films</code> dans la ligne où le curseur
   <code class="literal">c_films</code> est actuellement positionné :
   </p></div>

```sql
UPDATE films SET genre = 'Dramatic' WHERE CURRENT OF c_films;
```

<div class="pgContent"><p>
  </p><p id="UPDATE-LIMIT">
   Les mises à jour affectant de nombreuses lignes peuvent avoir des effets
   négatifs sur les performance d'un système, comme la fragmentation des
   tables, un retard de réplication plus important, et des contentions plus
   longues sur les verrous. Dans de telles situations, il est sensé de
   répartir l'opération en plusieurs morceaux, potentiellement avec une
   opération <code class="command">VACUUM</code> sur la table entre chaque morceau.
   Bien qu'il n'existe pas de clause <code class="literal">LIMIT</code> pour
   <code class="command">UPDATE</code>, il est possible d'obtenir un effet similaire
   en utilisant <a class="link" href="queries-with.html" title="7.8. Requêtes WITH (Common Table Expressions)">Common Table Expression</a>et
   une jointure sur soi-même. Avec la méthode d'accès aux tables standard de
   <span class="productname">PostgreSQL</span>, une jointure sur soi à partir de
   la colonne système <a class="link" href="ddl-system-columns.html#DDL-SYSTEM-COLUMNS-CTID">ctid</a>
   est très efficace :
</p></div>

```sql
WITH exceeded_max_retries AS (
  SELECT w.ctid FROM work_item AS w
    WHERE w.status = 'active' AND w.num_retries > 10
    ORDER BY w.retry_timestamp
    FOR UPDATE
    LIMIT 5000
)
UPDATE work_item SET status = 'failed'
  FROM exceeded_max_retries AS emr
  WHERE work_item.ctid = emr.ctid;
```

<div class="pgContent"><p>
   Cette commande devra être répétée jusqu'à ce qu'il n'y ait plus de lignes
   à mettre à jour.
   (Cette utilisation de <code class="structfield">ctid</code> est correcte
   parce que la requête est exécutée de façon répétée, évitant le
   problème des <code class="structfield">ctid</code> modifiés.)
   L'utilisation d'une clause <code class="literal">ORDER BY</code>
   permet à la commande de prioriser les lignes à mettre à jour ;
   elle permet aussi d'éviter des deadlocks avec d'autres opérations de
   mise à jour si elles utilisent le même tri. Si la contention des
   verrous devient un problème, alors la clause <code class="literal">SKIP LOCKED</code>
   peut être ajoutée à la <acronym class="acronym">CTE</acronym> pour empêcher plusieurs
   commandes de mettre à jour la même ligne. Néanmoins, un
   <code class="command">UPDATE</code> final sans <code class="literal">SKIP LOCKED</code> ou
   <code class="literal">LIMIT</code> sera alors nécessaire pour s'assurer qu'aucune ligne n'a été oubliée.
  </p></div>

## Compatibilité { id="id-1.9.3.183.10" }

<div class="pgContent"><p>
   Cette commande est conforme au standard <acronym class="acronym">SQL</acronym>, à
   l'exception des clauses <code class="literal">FROM</code> et <code class="literal">RETURNING</code>
   qui sont des extensions <span class="productname">PostgreSQL</span>.
  </p><p>
   D'autres systèmes de bases de données offrent l'option
   <code class="literal">FROM</code> dans laquelle la table cible est supposée être à nouveau
   indiquée dans le <code class="literal">FROM</code>.
   <span class="productname">PostgreSQL</span> n'interprète pas la clause <code class="literal">FROM</code>
   ainsi. Il est important d'en tenir compte lors du portage d'applications qui
   utilisent cette extension.
  </p><p>
   D'après le standard, la valeur source pour une sous-liste de noms de
   colonnes peut être toute expression de ligne renvoyant le bon nombre de
   colonnes. <span class="productname">PostgreSQL</span> autorise seulement la
   valeur source à être un <a class="link" href="sql-expressions.html#SQL-SYNTAX-ROW-CONSTRUCTORS" title="4.2.13. Constructeurs de lignes">constructeur de ligne</a>
   ou un sous-<code class="literal">SELECT</code>. Une valeur
   mise à jour pour une colonne individuelle peut être spécifiée en tant que
   <code class="literal">DEFAULT</code> dans le cas d'une liste d'expressions, mais pas à
   l'intérieur d'un sous-<code class="literal">SELECT</code>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-unlisten.html" title="UNLISTEN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> UNLISTEN</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-update.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-vacuum.html" title="VACUUM">VACUUM <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sql-update.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/update.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
