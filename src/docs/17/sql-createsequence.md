---
title: "CREATE SEQUENCE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE SEQUENCE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createsequence.html">18</a> / <strong>17</strong> / <a href="../16/sql-createsequence.html">16</a> / <a href="../15/sql-createsequence.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createschema.html" title="CREATE SCHEMA"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE SCHEMA</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-createsequence.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createserver.html" title="CREATE SERVER">CREATE SERVER <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATESEQUENCE"></a><div class="titlepage"></div><a id="id-1.9.3.81.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE SEQUENCE</span>

<div class="pgContent"><p>CREATE SEQUENCE — Définir un nouveau générateur de séquence</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">CREATE [ { TEMPORARY | TEMP } | UNLOGGED ] SEQUENCE [ IF NOT EXISTS ] <em class="replaceable"><code>name</code></em>
    [ AS <em class="replaceable"><code>type_donnee</code></em> ]
    [ INCREMENT [ BY ] <em class="replaceable"><code>increment</code></em> ]
    [ MINVALUE <em class="replaceable"><code>valeurmin</code></em> | NO MINVALUE ]
    [ MAXVALUE <em class="replaceable"><code>valeurmax</code></em> | NO MAXVALUE ]
    [ START [ WITH ] <em class="replaceable"><code>début</code></em> ]
    [ CACHE <em class="replaceable"><code>cache</code></em> ]
    [ [ NO ] CYCLE ]
    [ OWNED BY { <em class="replaceable"><code>nom_table</code></em>.<em class="replaceable"><code>nom_colonne</code></em> | NONE } ]
  </pre></div>

## Description { id="id-1.9.3.81.5" }

<div class="pgContent"><p>
   <code class="command">CREATE SEQUENCE</code> crée un nouveau générateur de
   séquence de nombres. Cela implique la création et l'initialisation d'une nouvelle table
   à une seule ligne nommée <em class="replaceable"><code>nom</code></em>. Le générateur appartient à
   l'utilisateur qui exécute la commande.
  </p><p>
   Si un nom de schéma est donné, la séquence est créée dans le schéma
   spécifié. Sinon, elle est créée dans le schéma courant. Les séquences
   temporaires existent dans un schéma spécial, il n'est donc pas utile
   de préciser un nom de schéma lors de la création d'une séquence temporaire. Le nom de
   la séquence doit être distinct du nom de toute autre relation (table, séquence,
   index, vue, vue matérialisée ou table distante) du même schéma.
  </p><p>
   Après la création d'une séquence, les fonctions
   <code class="function">nextval</code>, <code class="function">currval</code> et
   <code class="function">setval</code> sont utilisées pour agir sur la séquence. Ces fonctions sont
   documentées dans <a class="xref" href="functions-sequence.html" title="9.17. Fonctions de manipulation de séquence">Section 9.17</a>.
  </p><p>
   Bien qu'il ne soit pas possible de mettre à jour une séquence en accédant directement
   à la table, une requête telle que :

   </p></div>

```sql
SELECT * FROM nom;
   
```

<div class="pgContent"><p>

   peut être utilisée pour examiner les paramètres et l'état courant d'une séquence. En
   particulier, le champ <code class="literal">last_value</code> affiche la
   dernière valeur allouée par une session. (Cette valeur peut être rendue obsolète à
   l'affichage par des appels effectifs de <code class="function">nextval</code> dans des sessions
   concurrentes.)
  </p></div>

## Paramètres { id="id-1.9.3.81.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">TEMPORARY</code> ou <code class="literal">TEMP</code></span></dt><dd><p>
      Si ce paramètre est spécifié, l'objet séquence n'est créé que pour la session en cours
      et est automatiquement supprimé lors de la sortie de session. Les
      séquences permanentes portant le même nom ne sont pas visibles
      (dans cette session) tant que la séquence temporaire existe, sauf à être
      référencées par les noms qualifiés du schéma.
     </p></dd><dt><span class="term"><code class="literal">UNLOGGED</code></span></dt><dd><p>
      Si indiqué, la séquence est créée comme une séquence non journalisée. Les modifications
      d'une séquence non journalisée ne sont pas écrites dans les journaux de transactions.
      Leur état n'est donc pas garanti en cas de crash : une séquence non journalisée
      est automatiquement ré-initialisée à son état initial après un crash ou un arrêt non propre.
      Les séquences non journalisées ne sont pas répliquées vers des serveurs secondaires.
     </p><p>
      Contrairement aux tables non journalisées, les séquences non journalisées
      n'offrent pas d'avantages significatifs pour les performances. Cette
      option a principalement pour objectif d'être associée aux tables non
      journalisées via des colonnes d'identité ou des colonnes de type
      <code class="literal">serial</code> Dans ces cas, cela n'aurait pas de sens d'avoir
      la séquence journalisée et répliquée mais pas sa table associée.
     </p></dd><dt><span class="term"><code class="literal">IF NOT EXISTS</code></span></dt><dd><p>
      Ne renvoie pas une erreur si une relation de même nom existe déjà. Un
      message d'avertissement est renvoyé dans ce cas. Notez qu'il n'y a
      aucune garantie que la relation existante ressemble à la séquence qui
      aurait été créée. Il est même possible que cela ne soit pas une
      séquence.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) de la séquence à
      créer.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_donnee</code></em></span></dt><dd><p>
      La clause facultative <code class="literal">AS <em class="replaceable"><code>type_donnee</code></em></code>
      spécifie le type de donnée de la séquence.  Les types valides sont
      <code class="literal">smallint</code>, <code class="literal">integer</code>,
      et <code class="literal">bigint</code>.  <code class="literal">bigint</code> est le type par
      défault.  Le type de donnée détermine les valeurs minimales et maximales
      par défaut pour la séquence.
     </p></dd><dt><span class="term"><em class="replaceable"><code>incrément</code></em></span></dt><dd><p>
      La clause optionnelle
      <code class="literal">INCREMENT BY <em class="replaceable"><code>incrément</code></em></code>
      précise la
      valeur à ajouter à la valeur courante de la séquence pour créer une
      nouvelle valeur. Une valeur positive crée une séquence ascendante, une
      valeur négative une séquence descendante. 1 est la valeur par défaut.
     </p></dd><dt><span class="term"><em class="replaceable"><code>valeurmin</code></em><br /></span><span class="term"><code class="literal">NO MINVALUE</code></span></dt><dd><p>
      La clause optionnelle
      <code class="literal">MINVALUE <em class="replaceable"><code>valeurmin</code></em></code>
      détermine la valeur
      minimale de la séquence. Si cette clause n'est pas fournie
      ou si <code class="option">NO MINVALUE</code> est spécifié, alors les valeurs par
      défaut sont utilisées.   La valeur par défaut pour une séquence
      ascendante est 1.  La valeur par défaut pour une séquence descendante est
      la valeur minimale du type de donnée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>valeurmax</code></em><br /></span><span class="term"><code class="literal">NO MAXVALUE</code></span></dt><dd><p>
      La clause optionnelle <code class="literal">MAXVALUE <em class="replaceable"><code>valeurmax</code></em></code> détermine la valeur
      maximale de la séquence. Si cette clause n'est pas fournie ou si
      <code class="option">NO MAXVALUE</code> est spécifié, alors les valeurs par défaut
      sont utilisées. La valeur par défaut pour une séquence ascendante est la
      valeur maximale pour le type de données. La valeur par défaut pour une
      séquence descendante est -1.
     </p></dd><dt><span class="term"><em class="replaceable"><code>début</code></em></span></dt><dd><p>
      La clause optionnelle
      <code class="literal">START WITH <em class="replaceable"><code>début</code></em> </code>
      permet à la séquence de démarrer n'importe où.
      La valeur de début par défaut est
      <em class="replaceable"><code>valeurmin</code></em> pour les séquences ascendantes
      et <em class="replaceable"><code>valeurmax</code></em> pour les
      séquences descendantes.
     </p></dd><dt><span class="term"><em class="replaceable"><code>cache</code></em></span></dt><dd><p>
      La clause optionnelle
      <code class="literal">CACHE <em class="replaceable"><code>cache</code></em></code>
      spécifie le nombre de numéros de séquence à préallouer et stocker en mémoire pour un
      accès plus rapide. 1 est la valeur minimale (une seule valeur est
      engendrée à la fois, soit pas de cache) et la valeur
      par défaut.
     </p></dd><dt><span class="term"><code class="literal">CYCLE</code><br /></span><span class="term"><code class="literal">NO CYCLE</code></span></dt><dd><p>
      L'option <code class="literal">CYCLE</code> autorise la séquence à recommencer au
      début lorsque <em class="replaceable"><code>valeurmax</code></em> ou
      <em class="replaceable"><code>valeurmin</code></em> sont atteintes, respectivement, par
      une séquence ascendante ou descendante. Si la limite est
      atteinte, le prochain nombre engendré est respectivement
      <em class="replaceable"><code>valeurmin</code></em> ou
      <em class="replaceable"><code>valeurmax</code></em>.
     </p><p>
      Si <code class="literal">NO CYCLE</code> est spécifié, tout appel à
      <code class="function">nextval</code> alors que la séquence a atteint la valeur
      maximale (dans le cas d'une séquence ascendante) ou la valeur minimale (dans l'autre cas)
      retourne une erreur. En l'absence de précision, <code class="literal">NO CYCLE</code>
      est la valeur par défaut.
     </p></dd><dt><span class="term"><code class="literal">OWNED BY</code> <em class="replaceable"><code>nom_table</code></em>.<em class="replaceable"><code>nom_colonne</code></em><br /></span><span class="term"><code class="literal">OWNED BY NONE</code></span></dt><dd><p>
      L'option <code class="literal">OWNED BY</code> permet d'associer la séquence à une
      colonne de table spécifique. De cette façon, la séquence sera
      automatiquement supprimée si la colonne (ou la table entière) est supprimée.
      La table indiquée doit avoir le même propriétaire et être dans le même
      schéma que la séquence.
      <code class="literal">OWNED BY NONE</code>, valeur par défaut, indique qu'il n'y a
      pas d'association.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.81.7" }

<div class="pgContent"><p>
   <code class="command">DROP SEQUENCE</code> est utilisé pour supprimer une séquence.
  </p><p>
   Les séquences sont fondées sur l'arithmétique <code class="type">bigint</code>, leur échelle
   ne peut donc pas excéder l'échelle d'un entier sur huit octets
   (-9223372036854775808 à 9223372036854775807).
  </p><p>
   Comme les appels à <code class="function">nextval</code> et <code class="function">setval</code>
   ne sont jamais annulés, les objets séquences ne peuvent pas être utilisés
   si des affectations <span class="quote">« <span class="quote">sans trous</span> »</span> sont nécessaires. Il est
   possible de construire une affectation sans trou en utilisant des verrous
   exclusifs sur une table contenant un compteur. Cependant, cette solution
   est bien plus coûteuse que les objets séquences, tout spécialement si un
   grand nombre de transactions ont besoin de numéro de séquence en parallèle.
  </p><p>
   Des résultats inattendus peuvent être obtenus dans le cas d'un
   paramétrage de <em class="replaceable"><code>cache</code></em> supérieur
   à un pour une séquence utilisée concurrentiellement par
   plusieurs sessions. Chaque session alloue et cache des valeurs de
   séquences successives lors d'un accès à la séquence et augmente en conséquence la
   valeur de <code class="literal">last_value</code>. Les <em class="replaceable"><code>cache</code></em>-1
   appels suivants de <code class="function">nextval</code> au cours de la session
   session retourne simplement les valeurs préallouées sans toucher à la
   séquence. De ce fait, tout nombre alloué mais non utilisé au cours d'une session est
   perdu à la fin de la session, créant ainsi des <span class="quote">« <span class="quote">trous</span> »</span> dans
   la séquence.
  </p><p>
   De plus, bien qu'il soit garanti que des sessions différentes engendrent
   des valeurs de séquence distinctes, si l'on considère toutes les sessions,
   les valeurs peuvent ne pas être engendrées séquentiellement.
   Par exemple, avec un paramétrage du
   <em class="replaceable"><code>cache</code></em> à 10, la session A peut réserver
   les valeurs 1..10 et récupérer <code class="function">nextval</code>=1 ; la
   session B peut alors réserver les valeurs 11..20 et récupérer
   <code class="function">nextval</code>=11 avant que la session A n'ait engendré
   <code class="function">nextval</code>=2.
   De ce fait, un paramétrage de <em class="replaceable"><code>cache</code></em> à un
   permet d'assumer que les valeurs retournées par <code class="function">nextval</code> sont
   engendrées séquentiellement ; avec un
   <em class="replaceable"><code>cache</code></em> supérieur,
   on ne peut qu'assumer que les valeurs retournées par <code class="function">nextval</code>
   sont tous distinctes, non qu'elles sont réellement engendrées
   séquentiellement. De plus, <code class="literal">last_value</code> reflète la dernière
   valeur réservée pour toutes les sessions, que <code class="function">nextval</code> ait ou non
   retourné cette valeur.
  </p><p>
   D'autre part, <code class="function">setval</code> exécuté sur une telle
   séquence n'est pas pris en compte par les autres sessions avant qu'elle n'aient
   utilisé toutes les valeurs préallouées et cachées.
  </p></div>

## Exemples { id="id-1.9.3.81.8" }

<div class="pgContent"><p>
   Créer une séquence ascendante appelée <code class="literal">serie</code>, démarrant à
   101 :
   </p></div>

```sql
CREATE SEQUENCE serie START 101;
   
```

<div class="pgContent"><p>
  </p><p>
   Sélectionner le prochain numéro de cette séquence :
   </p></div>

```sql
SELECT nextval('serie');

 nextval
---------
     101
   
```

<div class="pgContent"><p>
  </p><p>
   Récupérer le prochain numéro d'une séquence :
   </p></div>

```sql
SELECT nextval('serial');

 nextval
---------
     102
   
```

<div class="pgContent"><p>
  </p><p>
   Utiliser cette séquence dans une commande <code class="command">INSERT</code> :
   </p></div>

```sql
INSERT INTO distributors VALUES (nextval('serie'), 'nothing');
   
```

<div class="pgContent"><p>
  </p><p>
   Mettre à jour la valeur de la séquence après un <code class="command">COPY
    FROM</code> :
   </p></div>

```sql
BEGIN;
COPY distributeurs FROM 'fichier_entrees';
SELECT setval('serie', max(id)) FROM distributeurs;
END;
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.81.9" }

<div class="pgContent"><p>
   <code class="command">CREATE SEQUENCE</code> est conforme au standard
   <acronym class="acronym">SQL</acronym>, exception faites des remarques suivantes :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Obtenir la prochaine valeur se fait en utilisant la fonction
      <code class="function">nextval()</code> au lieu de l'expression standard
      <code class="command">NEXT VALUE FOR</code>.
     </p></li><li class="listitem"><p>
      La clause <code class="literal">OWNED BY</code> est une extension
      <span class="productname">PostgreSQL</span>.
     </p></li></ul></div><p>
  </p></div>

## Voir aussi { id="id-1.9.3.81.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-altersequence.html" title="ALTER SEQUENCE"><span class="refentrytitle">ALTER SEQUENCE</span></a>, <a class="xref" href="sql-dropsequence.html" title="DROP SEQUENCE"><span class="refentrytitle">DROP SEQUENCE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createschema.html" title="CREATE SCHEMA"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE SCHEMA</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-createsequence.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createserver.html" title="CREATE SERVER">CREATE SERVER <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-createsequence.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_sequence.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
