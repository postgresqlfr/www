---
title: "F.42. tcn -- une fonction trigger pour notifier les processus en écoute de modifications sur le contenu de la table"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">tcn  --  une fonction trigger pour notifier les processus en écoute
  de modifications sur le contenu de la table</span><div class="supported-versions">Supported Versions: <a href="../18/tcn.html">18</a> / <strong>17</strong> / <a href="../16/tcn.html">16</a> / <a href="../15/tcn.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tablefunc.html" title="F.41. tablefunc  --  fonctions qui renvoient des tables (crosstab et autres)">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="test-decoding.html" title="F.43. test_decoding  --  module d'exemple et de test pour le décodage&#10;  logique des journaux de transactions en SQL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.41. tablefunc  --  fonctions qui renvoient des tables (<code class="function">crosstab</code> et autres) </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> F.43. test_decoding  --  module d'exemple et de test pour le décodage
  logique des journaux de transactions en SQL</td></tr></table></div></div>

## F\.42\. tcn \-\- une fonction trigger pour notifier les processus en écoute de modifications sur le contenu de la table { id="TCN" }

<div class="pgContent"><a id="id-1.11.7.53.2" class="indexterm"></a><a id="id-1.11.7.53.3" class="indexterm"></a><p>
  Le module <code class="filename">tcn</code> fournit une fonction trigger qui notifie
  les processus à l'écoute de changement sur toutes les tables sur lesquelles
  elle est attachée. Elle doit être utilisée dans un trigger
  <code class="literal">AFTER</code> et <code class="literal">FOR EACH ROW</code>.
 </p><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut <code class="literal">CREATE</code>
  sur la base de données courante.
 </p><p>
  Un seul paramètre peut être fourni à la fonction dans une instruction
  <code class="literal">CREATE TRIGGER</code> et il est optionnel. S'il est
  fourni, il sera utilisé comme nom de canal pour les notifications. S'il est
  omis, <code class="literal">tcn</code> sera utilisé comme nom de canal.
 </p><p>
  Le contenu des notifications consiste en le nom de la table, une lettre pour
  indiquer le type d'opération réalisée, et des paires nom de colonne/valeur
  pour les colonnes de la clé primaire. Chaque partie est séparée de la suivante
  par une virgule. Pour faciliter l'analyse en utilisant des expressions
  régulières, les noms de tables et de colonnes sont toujours entourés
  de guillemets doubles et les valeurs sont toujours entourées de guillemets
  simples. Les guillemets à l'intérieur sont doublés.
 </p><p>
  Voici un bref exemple d'utilisation de cette extension :

  </p><pre class="programlisting">
test=# create table tcndata
test-#   (
test(#     a int not null,
test(#     b date not null,
test(#     c text,
test(#     primary key (a, b)
test(#   );
CREATE TABLE
test=# create trigger tcndata_tcn_trigger
test-#   after insert or update or delete on tcndata
test-#   for each row execute function triggered_change_notification();
CREATE TRIGGER
test=# listen tcn;
LISTEN
test=# insert into tcndata values (1, date '2012-12-22', 'one'),
test-#                            (1, date '2012-12-23', 'another'),
test-#                            (2, date '2012-12-23', 'two');
INSERT 0 3
Asynchronous notification "tcn" with payload ""tcndata",I,"a"='1',"b"='2012-12-22'" received from server process with PID 22770.
Asynchronous notification "tcn" with payload ""tcndata",I,"a"='1',"b"='2012-12-23'" received from server process with PID 22770.
Asynchronous notification "tcn" with payload ""tcndata",I,"a"='2',"b"='2012-12-23'" received from server process with PID 22770.
test=# update tcndata set c = 'uno' where a = 1;
UPDATE 2
Asynchronous notification "tcn" with payload ""tcndata",U,"a"='1',"b"='2012-12-22'" received from server process with PID 22770.
Asynchronous notification "tcn" with payload ""tcndata",U,"a"='1',"b"='2012-12-23'" received from server process with PID 22770.
test=# delete from tcndata where a = 1 and b = date '2012-12-22';
DELETE 1
Asynchronous notification "tcn" with payload ""tcndata",D,"a"='1',"b"='2012-12-22'" received from server process with PID 22770.
  </pre><p>
 </p></div>
