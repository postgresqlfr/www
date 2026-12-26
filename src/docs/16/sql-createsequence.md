<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CREATE SEQUENCE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-createschema.html" title="CREATE SCHEMA" /><link rel="next" href="sql-createserver.html" title="CREATE SERVER" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE SEQUENCE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createschema.html" title="CREATE SCHEMA">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createserver.html" title="CREATE SERVER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE SCHEMA </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE SERVER</td></tr></table></div><div class="refentry" id="SQL-CREATESEQUENCE"><div class="titlepage"></div><a id="id-1.9.3.81.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CREATE SEQUENCE</span></h2><p>CREATE SEQUENCE — Définir un nouveau générateur de séquence</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">CREATE [ { TEMPORARY | TEMP } | UNLOGGED ] SEQUENCE [ IF NOT EXISTS ] <em class="replaceable"><code>name</code></em>
    [ AS <em class="replaceable"><code>type_donnee</code></em> ]
    [ INCREMENT [ BY ] <em class="replaceable"><code>increment</code></em> ]
    [ MINVALUE <em class="replaceable"><code>valeurmin</code></em> | NO MINVALUE ]
    [ MAXVALUE <em class="replaceable"><code>valeurmax</code></em> | NO MAXVALUE ]
    [ START [ WITH ] <em class="replaceable"><code>début</code></em> ]
    [ CACHE <em class="replaceable"><code>cache</code></em> ]
    [ [ NO ] CYCLE ]
    [ OWNED BY { <em class="replaceable"><code>nom_table</code></em>.<em class="replaceable"><code>nom_colonne</code></em> | NONE } ]
  </pre></div><div class="refsect1" id="id-1.9.3.81.5"><h2>Description</h2><p>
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

   </p><pre class="programlisting">SELECT * FROM <em class="replaceable"><code>nom</code></em>;
   </pre><p>

   peut être utilisée pour examiner les paramètres et l'état courant d'une séquence. En
   particulier, le champ <code class="literal">last_value</code> affiche la
   dernière valeur allouée par une session. (Cette valeur peut être rendue obsolète à
   l'affichage par des appels effectifs de <code class="function">nextval</code> dans des sessions
   concurrentes.)
  </p></div><div class="refsect1" id="id-1.9.3.81.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">TEMPORARY</code> ou <code class="literal">TEMP</code></span></dt><dd><p>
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
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.81.7"><h2>Notes</h2><p>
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
  </p></div><div class="refsect1" id="id-1.9.3.81.8"><h2>Exemples</h2><p>
   Créer une séquence ascendante appelée <code class="literal">serie</code>, démarrant à
   101 :
   </p><pre class="programlisting">CREATE SEQUENCE serie START 101;
   </pre><p>
  </p><p>
   Sélectionner le prochain numéro de cette séquence :
   </p><pre class="programlisting">SELECT nextval('serie');

 nextval
---------
     101
   </pre><p>
  </p><p>
   Récupérer le prochain numéro d'une séquence :
   </p><pre class="programlisting">
SELECT nextval('serial');

 nextval
---------
     102
   </pre><p>
  </p><p>
   Utiliser cette séquence dans une commande <code class="command">INSERT</code> :
   </p><pre class="programlisting">INSERT INTO distributors VALUES (nextval('serie'), 'nothing');
   </pre><p>
  </p><p>
   Mettre à jour la valeur de la séquence après un <code class="command">COPY
    FROM</code> :
   </p><pre class="programlisting">BEGIN;
COPY distributeurs FROM 'fichier_entrees';
SELECT setval('serie', max(id)) FROM distributeurs;
END;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.81.9"><h2>Compatibilité</h2><p>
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
  </p></div><div class="refsect1" id="id-1.9.3.81.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-altersequence.html" title="ALTER SEQUENCE"><span class="refentrytitle">ALTER SEQUENCE</span></a>, <a class="xref" href="sql-dropsequence.html" title="DROP SEQUENCE"><span class="refentrytitle">DROP SEQUENCE</span></a></span></div></div></div></body></html>