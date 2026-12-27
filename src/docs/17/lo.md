---
title: "F.21. lo -- gérer les Large Objects"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">lo  --  gérer les Large Objects</span><div class="supported-versions">Supported Versions: <a href="../18/lo.html">18</a> / <strong>17</strong> / <a href="../16/lo.html">16</a> / <a href="../15/lo.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="isn.html" title="F.20. isn  --  types de données pour les nombres du standard international&#10;  (ISBN, EAN, UPC, etc.)">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ltree.html" title="F.22. ltree  --  type de données hiérarchique style arbre">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.20. isn  --  types de données pour les nombres du standard international
  (ISBN, EAN, UPC, etc.) </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> F.22. ltree  --  type de données hiérarchique style arbre</td></tr></table></div></div>

## F\.21\. lo \-\- gérer les Large Objects { id="LO" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="lo.html#LO-RATIONALE">F.21.1. Aperçu</a></span></dt><dt><span class="sect2"><a href="lo.html#LO-HOW-TO-USE">F.21.2. Comment l'utiliser</a></span></dt><dt><span class="sect2"><a href="lo.html#LO-LIMITATIONS">F.21.3. Limites</a></span></dt><dt><span class="sect2"><a href="lo.html#LO-AUTHOR">F.21.4. Auteur</a></span></dt></dl></div><a id="id-1.11.7.32.2" class="indexterm"></a><p>
  Le module <code class="filename">lo</code> ajoute un support des « Large
  Objects » (aussi appelé LO ou BLOB). Il inclut le type de données
  <code class="type">lo</code> et un trigger <code class="function">lo_manage</code>.
 </p><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut <code class="literal">CREATE</code>
  sur la base de données courante.
 </p></div>

### F\.21\.1\. Aperçu { id="LO-RATIONALE" }

<div class="pgContent"><p>
   Un des problèmes avec le pilote JDBC (mais cela affecte aussi le pilote
   ODBC) est que la spécification suppose que les références aux BLOB (Binary
   Large OBject) sont stockées dans une table et que, si une entrée est
   modifiée, le BLOB associé est supprimé de cette base.
  </p><p>
   En l'état actuel de <span class="productname">PostgreSQL</span>, ceci n'arrive
   pas. Les <span class="quote">« <span class="quote">Large Objects</span> »</span> sont traités comme des objets
   propres ; une entrée de table peut référencer un <span class="quote">« <span class="quote">Large
    Object</span> »</span> par son OID, mais plusieurs tables peuvent référencer le
   même OID. Donc, le système ne supprime pas un <span class="quote">« <span class="quote">Large Object</span> »</span>
   simplement parce que vous modifiez ou supprimez une entrée contenant un tel
   OID.
  </p><p>
   Ceci n'est pas un problème pour les applications spécifiques à
   <span class="productname">PostgreSQL</span> mais un code standard utilisant JDBC
   ou ODBC ne supprimera pas ces objets, ceci aboutissant à des <span class="quote">« <span class="quote">Large
    Objects</span> »</span> orphelins  --  des objets qui ne sont référencés par
   personne et occupant de la place.
  </p><p>
   Le module <code class="filename">lo</code> permet de corriger ceci en attachant un
   trigger aux tables contenant des colonnes de référence des LO. Le trigger
   fait essentiellement un <code class="function">lo_unlink</code> quand vous supprimez
   ou modifiez une valeur référencée un <span class="quote">« <span class="quote">Large Object</span> »</span>. Quand vous
   utilisez ce trigger, vous supposez que, dans toute la base de données, il
   n'existe qu'une seule référence d'un <span class="quote">« <span class="quote">Large Object</span> »</span> référencé
   dans une colonne contrôlée par un trigger !
  </p><p>
   Le module fournit aussi un type de données <code class="type">lo</code>, qui n'est qu'un
   <a class="glossterm" href="glossary.html#GLOSSARY-DOMAIN"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-DOMAIN" title="Domain">domaine</a></em></a>
   sur le type <code class="type">oid</code>. Il est utile pour différencier les
   colonnes de la base qui contiennent des références d'objet de ceux qui
   contiennent des OID sur d'autres choses. Vous n'avez pas besoin d'utiliser
   le type <code class="type">lo</code> pour utiliser le trigger mais cela facilite le
   travail pour garder la trace des colonnes de votre base qui représentent
   des <span class="quote">« <span class="quote">Large Objects</span> »</span> que vous gérez avec le trigger. Une rumeur
   dit aussi que le pilote ODBC a du mal si vous n'utilisez pas le type
   <code class="type">lo</code> pour les colonnes BLOB.
  </p></div>

### F\.21\.2\. Comment l'utiliser { id="LO-HOW-TO-USE" }

<div class="pgContent"><p>
   Voici un exemple d'utilisation :
  </p><pre class="programlisting">
   CREATE TABLE image (title TEXT, raster lo);

   CREATE TRIGGER t_raster BEFORE UPDATE OR DELETE ON image
     FOR EACH ROW EXECUTE FUNCTION lo_manage(raster);
  </pre><p>
   Pour chaque colonne qui contiendra des références uniques aux <span class="quote">« <span class="quote">Large
    Objects</span> »</span>, créez un trigger <code class="literal">BEFORE UPDATE OR
    DELETE</code> trigger, et donnez le nom de la colonne comme argument du
   trigger. Vous pouvez aussi restreindre le trigger pour ne s'exécuter que
   sur les mises à jour de la colonne en utilisant <code class="literal">BEFORE UPDATE
    OF</code> <em class="replaceable"><code>nom_colonne</code></em>. Si
   vous avez plusieurs colonnes <code class="type">lo</code> dans la même table, créez un
   trigger séparé pour chacune en vous souvenant de donner un nom différent à
   chaque trigger sur la même table.
  </p></div>

### F\.21\.3\. Limites { id="LO-LIMITATIONS" }

<div class="pgContent"><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Supprimer une table résultera quand même en des objets orphelins pour
     tous les objets qu'elle contient, car le trigger n'est pas exécuté. Vous
     pouvez éviter ceci en faisant précéder le <code class="command">DROP TABLE</code>
     avec <code class="command">DELETE FROM <em class="replaceable"><code>table</code></em></code>.
    </p><p>
     <code class="command">TRUNCATE</code> présente le même danger.
    </p><p>
     Si vous avez déjà, ou suspectez avoir, des <span class="quote">« <span class="quote">Large Objects</span> »</span>
     orphelins, voir le module <a class="xref" href="vacuumlo.html" title="vacuumlo"><span class="refentrytitle"><span class="application">vacuumlo</span></span></a> (<a class="xref" href="vacuumlo.html" title="vacuumlo"><span class="refentrytitle"><span class="application">vacuumlo</span></span></a>) pour vous aider à les nettoyer. Une bonne idée est
     d'exécuter <span class="application">vacuumlo</span> occasionnellement pour
     s'assurer du ménage réalisé par le trigger
     <code class="function">lo_manage</code>.
    </p></li><li class="listitem"><p>
     Quelques interfaces peuvent créer leurs propres tables et n'ajouteront pas
     les triggers associés. De plus, les utilisateurs peuvent oublier de créer
     les triggers, ou ne pas savoir le faire.
    </p></li></ul></div></div>

### F\.21\.4\. Auteur { id="LO-AUTHOR" }

<div class="pgContent"><p>
   Peter Mount <code class="email">&lt;<a class="email" href="mailto:peter@retep.org.uk">peter@retep.org.uk</a>&gt;</code>
  </p></div>
