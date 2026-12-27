---
title: "6.4. Renvoyer des données provenant de lignes modifiées"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="dml.html">Manipulation de données</a></span> » <span class="breadcrumb-node">Renvoyer des données provenant de lignes modifiées</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/dml-returning.html">17</a> / <a href="../16/dml-returning.html">16</a> / <a href="../15/dml-returning.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="dml-delete.html" title="6.3. Supprimer des données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dml.html" title="Chapitre 6. Manipulation de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="queries.html" title="Chapitre 7. Requêtes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">6.3. Supprimer des données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 7. Requêtes</td></tr></table></div></div>

## 6\.4\. Renvoyer des données provenant de lignes modifiées { id="DML-RETURNING" }

<div class="pgContent"><a id="id-1.5.5.6.2" class="indexterm"></a><a id="id-1.5.5.6.3" class="indexterm"></a><a id="id-1.5.5.6.4" class="indexterm"></a><a id="id-1.5.5.6.5" class="indexterm"></a><a id="id-1.5.5.6.6" class="indexterm"></a><p>
   Parfois, il est intéressant d'obtenir des données de lignes modifiées
   pendant qu'elles sont manipulées. Les commandes <code class="command">INSERT</code>,
   <code class="command">UPDATE</code>, <code class="command">DELETE</code> et
   <code class="command">MERGE</code> ont toutes une
   clause <code class="literal">RETURNING</code> optionnelle qui le permet.
   L'utilisation de la clause <code class="literal">RETURNING</code> évite l'exécution
   d'une requête supplémentaire pour coller les données, et est
   particulièrement intéressante quand il serait difficile d'identifier
   autrement les lignes modifiées.
  </p><p>
   Le contenu autorisé d'une clause <code class="literal">RETURNING</code> est identique
   à celui de la liste de sortie d'une commande <code class="command">SELECT</code>
   (voir <a class="xref" href="queries-select-lists.html" title="7.3. Listes de sélection">Section 7.3</a>). Elle peut contenir les noms
   des colonnes de la table cible ou des expressions utilisant ces colonnes.
   Un raccourci habituel est <code class="literal">RETURNING *</code>, qui sélectionne
   toutes les colonnes de la table cible, dans l'ordre de définition.
  </p><p>
   Avec un <code class="command">INSERT</code>, les données disponibles par défaut à
   <code class="literal">RETURNING</code> sont la ligne qui a été insérée. Ceci n'est pas
   utile pour les insertions simples, car cela ne fera que répéter les données
   fournies par le client, mais cela peut devenir très utile si la commande se
   base sur les valeurs calculées par défaut. Par exemple, lors de
   l'utilisation d'une colonne <a class="link" href="datatype-numeric.html#DATATYPE-SERIAL" title="8.1.4. Types seriés"><code class="type">serial</code></a> fournissant des
   identifiants uniques, <code class="literal">RETURNING</code> peut renvoyer
   l'identifiant affecté à une nouvelle ligne :
</p><pre class="programlisting">
CREATE TABLE utilisateurs (prenom text, nom text, id serial primary key);

INSERT INTO utilisateurs (prenom, nom) VALUES ('Joe', 'Cool') RETURNING id;
   </pre><p>
   La clause <code class="literal">RETURNING</code> est aussi très utile avec un
   <code class="literal">INSERT ... SELECT</code>
  </p><p>
   Dans un <code class="command">UPDATE</code>, les données disponibles par défaut pou
   la clause
   <code class="literal">RETURNING</code> correspondent au nouveau contenu de la ligne
   modifiée. Par exemple :
   </p><pre class="programlisting">
UPDATE produits SET prix = prix * 1.10
  WHERE prix &lt;= 99.99
  RETURNING nom, prix AS nouveau_prix;
   </pre><p>
  </p><p>
   Dans un <code class="command">DELETE</code>, les données disponibles par défaut pour
   la clause <code class="literal">RETURNING</code> correspondent au contenu de la ligne
   supprimée. Par exemple :
   </p><pre class="programlisting">
DELETE FROM produits
  WHERE date_perime = 'today'
  RETURNING *;
   </pre><p>
  </p><p>
   Dans un <code class="command">MERGE</code>, les données disponibles par défaut pour
   la clause
   <code class="literal">RETURNING</code> est le contenu de la ligne cible ainsi que le
   contenu de la ligne cible insérée, mise à jour ou supprimée. Comme il est
   souvent commun que la source et la cible aient un grand nombre de colonnes
   en commun, indiquer <code class="literal">RETURNING *</code> peut ajouter un grand
   nombre de colonnes dupliquées, donc il est souvent plus utile de le
   qualifier pour qu'il ne renvoie que la ligne source ou cible. Par
   exemple :
</p><pre class="programlisting">
MERGE INTO products p USING new_products n ON p.product_no = n.product_no
  WHEN NOT MATCHED THEN INSERT VALUES (n.product_no, n.name, n.price)
  WHEN MATCHED THEN UPDATE SET name = n.name, price = n.price
  RETURNING p.*;
</pre><p>
  </p><p>
   Dans chacune de ces commandes, il est également possible de retourner
   explicitement l'ancien et le nouveau contenu de la ligne modifiée. Par
   exemple :
</p><pre class="programlisting">
UPDATE products SET price = price * 1.10
  WHERE price &lt;= 99.99
  RETURNING name, old.price AS old_price, new.price AS new_price,
            new.price - old.price AS price_change;
</pre><p>
   Dans cet exemple, écrire <code class="literal">new.price</code> revient au même
   que d'écrire simplement <code class="literal">price</code>, mais cela rend le
   sens plus clair.
  </p><p>
   Cette syntaxe pour retourner les anciennes et nouvelles valeurs est
   disponible dans les commandes <code class="command">INSERT</code>,
   <code class="command">UPDATE</code>, <code class="command">DELETE</code> et
   <code class="command">MERGE</code>, mais typiquement les anciennes valeurs seront
   <code class="literal">NULL</code> pour un <code class="command">INSERT</code>, et les
   nouvelles valeurs seront <code class="literal">NULL</code> pour un
   <code class="command">DELETE</code>. Cependant, il existe des situations où cela
   peut toujours être utile pour ces commandes. Par exemple, dans un
   <code class="command">INSERT</code> avec une clause
   <a class="link" href="sql-insert.html#SQL-ON-CONFLICT" title="Clause ON CONFLICT"><code class="literal">ON CONFLICT DO UPDATE</code></a>,
   les anciennes valeurs seront non-<code class="literal">NULL</code> pour les lignes
   en conflit. De même, si un <code class="command">DELETE</code> est transformé en
   <code class="command">UPDATE</code> par une
   <a class="link" href="sql-createrule.html" title="CREATE RULE">règle de réécriture</a>, les nouvelles
   valeurs peuvent être non-<code class="literal">NULL</code>.
  </p><p>
   Si des triggers (<a class="xref" href="triggers.html" title="Chapitre 37. Triggers (triggers)">Chapitre 37</a>) sont définis sur la table
   cible, les données disponibles pour la clause <code class="literal">RETURNING</code>
   correspondent à la ligne modifiée par les triggers. De ce fait, une
   utilisation courante de la clause <code class="literal">RETURNING</code> est
   d'inspecter les colonnes calculées par les triggers.
  </p></div>
