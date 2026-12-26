<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER SEQUENCE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-alterschema.html" title="ALTER SCHEMA" /><link rel="next" href="sql-alterserver.html" title="ALTER SERVER" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER SEQUENCE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterschema.html" title="ALTER SCHEMA">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alterserver.html" title="ALTER SERVER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER SCHEMA </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER SERVER</td></tr></table></div><div class="refentry" id="SQL-ALTERSEQUENCE"><div class="titlepage"></div><a id="id-1.9.3.30.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER SEQUENCE</span></h2><p>
   ALTER SEQUENCE
   — 
   Modifier la définition d'un générateur de séquence
  </p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">ALTER SEQUENCE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em>
    [ AS <em class="replaceable"><code>type_donnee</code></em> ]
    [ INCREMENT [ BY ] <em class="replaceable"><code>incrément</code></em> ]
    [ MINVALUE <em class="replaceable"><code>valeurmin</code></em> | NO MINVALUE ] [ MAXVALUE <em class="replaceable"><code>valeurmax</code></em> | NO MAXVALUE ]
    [ START [ WITH ] <em class="replaceable"><code>début</code></em> ]
    [ RESTART [ [ WITH ] <em class="replaceable"><code>nouveau_début</code></em> ] ]
    [ CACHE <em class="replaceable"><code>cache</code></em> ] [ [ NO ] CYCLE ]
    [ OWNED BY { <em class="replaceable"><code>nom_table</code></em>.<em class="replaceable"><code>nom_colonne</code></em> | NONE } ]
ALTER SEQUENCE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> SET { LOGGED | UNLOGGED }
ALTER SEQUENCE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER SEQUENCE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER SEQUENCE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
  </pre></div><div class="refsect1" id="id-1.9.3.30.5"><h2>Description</h2><p>
   <code class="command">ALTER SEQUENCE</code> modifie les paramètres d'un générateur de
   séquence. Tout paramètre non précisé dans la commande <code class="command">ALTER
   SEQUENCE</code> conserve sa valeur précédente.
   Pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et ce rôle
   doit avoir le droit <code class="literal">CREATE</code> sur le schéma de la séquence.
   (ces restrictions permettent de s'assurer que
   modifier le propriétaire ne fait rien de plus que ce que vous pourriez faire
   en supprimant puis recréant la séquence ; néanmoins un superutilisateur
   peut déjà modifier le propriétaire de toute séquence).
  </p><p>
   Seul le propriétaire de la séquence peut utiliser <code class="command">ALTER
   SEQUENCE</code>. Pour modifier le schéma de la séquence, il faut posséder
   le droit <code class="literal">CREATE</code> sur le nouveau schéma.
  </p></div><div class="refsect1" id="id-1.9.3.30.6"><h2>Paramètres</h2><p>
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
       Le nom de la séquence à modifier (éventuellement qualifié du nom du
       schéma).
      </p></dd><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
       Ne retourne pas d'erreur si la séquence n'existe pas. Seul un message
       d'avertissement est retourné dans ce cas.
      </p></dd><dt><span class="term"><em class="replaceable"><code>type_donnée</code></em></span></dt><dd><p>
       La clause facultative <code class="literal">AS <em class="replaceable"><code>type_donnee</code></em></code> change le type de
       données de la séquence. Les types valides sont
       <code class="literal">smallint</code>, <code class="literal">integer</code> et
       <code class="literal">bigint</code>.
      </p><p>
       Changer le type de donnée change automatiquement les valeurs minimales et
       maximales de la séquence si et seulement si les précédentes valeurs
       minimales et maximales étaient les valeurs minimales et maximales de
       l'ancien type de donnée (autrement dit, si la séquence avait été créée en
       utilisant <code class="literal">NO MINVALUE</code> ou <code class="literal">NO
       MAXVALUE</code>, de manière implicite ou explicite). Sinon les valeurs
       minimales et maximales sont préservées, à moins que de nouvelles valeurs
       soient spécifiées dans la même commande. Si les nouvelles valeurs
       minimales et maximales ne rentrent pas dans le nouveau type de donnée,
       une erreur sera générée.
      </p></dd><dt><span class="term"><em class="replaceable"><code>incrément</code></em></span></dt><dd><p>
       La clause <code class="literal">INCREMENT BY <em class="replaceable"><code>incrément</code></em></code> est optionnelle. Une
       valeur positive crée une séquence croissante, une valeur négative une
       séquence décroissante. Lorsque cette clause n'est pas spécifiée, la
       valeur de l'ancien incrément est conservée.
      </p></dd><dt><span class="term"><em class="replaceable"><code>valeurmin</code></em><br /></span><span class="term"><code class="literal">NO MINVALUE</code></span></dt><dd><p>
       La clause optionnelle <code class="literal">MINVALUE <em class="replaceable"><code>valeurmin</code></em></code>, détermine la valeur
       minimale de la séquence. Si <code class="literal">NO MINVALUE</code> est utilisé,
       les valeurs par défaut, 1 et la valeur minimale du type de donnée sont
       utilisées respectivement pour les séquences croissantes et décroissantes.
       Si aucune option n'est précisée, la valeur minimale courante est
       conservée.
      </p></dd><dt><span class="term"><em class="replaceable"><code>valeurmax</code></em><br /></span><span class="term"><code class="literal">NO MAXVALUE</code></span></dt><dd><p>
       La clause optionnelle <code class="literal">MAXVALUE <em class="replaceable"><code>valeurmax</code></em></code> détermine la valeur
       maximale de la séquence. Si <code class="literal">NO MAXVALUE</code> est utilisé,
       la valeur maximale du type de données et -1 sont utilisées respectivement
       pour les séquences croissantes et décroissantes comme valeurs par défaut.
       Si aucune option n'est précisée, la valeur maximale courante est
       conservée.
      </p></dd><dt><span class="term"><em class="replaceable"><code>début</code></em></span></dt><dd><p>
       La clause optionnelle <code class="literal">START WITH <em class="replaceable"><code>début</code></em></code> modifie la valeur de
       départ enregistré pour la séquence. Cela n'a pas d'effet sur la valeur
       <span class="emphasis"><em>actuelle</em></span> de celle-ci ; cela configure la valeur
       que les prochaines commandes <code class="command">ALTER SEQUENCE RESTART</code>
       utiliseront.
      </p></dd><dt><span class="term"><em class="replaceable"><code>restart</code></em></span></dt><dd><p>
       La clause optionnelle <code class="literal">RESTART [ WITH <em class="replaceable"><code>restart</code></em> ]</code> modifie la valeur
       actuelle de la séquence. C'est équivalent à l'appel de la fonction
       <code class="function">setval</code> avec <code class="literal">is_called</code> =
       <code class="literal">false</code> : la valeur spécifiée sera renvoyée par le
       <span class="emphasis"><em>prochain</em></span> appel à <code class="function">nextval</code>.
       Écrire <code class="literal">RESTART</code> sans valeur pour <em class="replaceable"><code>restart</code></em> est équivalent à fournir la
       valeur de début enregistrée par <code class="command">CREATE SEQUENCE</code> ou par
       <code class="command">ALTER SEQUENCE START WITH</code>.
      </p><p>
       En contraste avec un appel à <code class="function">setval</code>, une opération
       <code class="literal">RESTART</code> sur une séquence est transactionnelle et
       empêche les transactions concurrentes d'obtenir des nombres de la même
       séquence. Si ce n'est pas le mode désiré, <code class="function">setval</code>
       doit être utilisé.
      </p></dd><dt><span class="term"><em class="replaceable"><code>cache</code></em></span></dt><dd><p>
       La clause <code class="literal">CACHE <em class="replaceable"><code>cache</code></em></code> active la préallocation
       des numéros de séquences et leur stockage en mémoire pour en accélerer
       l'accès. 1 est la valeur minimale (une seule valeur est engendrée à la
       fois, donc pas de cache). Lorsque la clause n'est pas spécifiée,
       l'ancienne valeur est conservée.
      </p></dd><dt><span class="term"><code class="literal">CYCLE</code></span></dt><dd><p>
       Le mot clé optionnel <code class="literal">CYCLE</code> est utilisé pour autoriser
       la séquence à boucler lorsque <em class="replaceable"><code>valeurmax</code></em> ou <em class="replaceable"><code>valeurmin</code></em> est atteint par,
       respectivement, une séquence croissante ou décroissante. Lorsque la
       limite est atteinte, le prochain numéro engendré est, respectivement,
       <em class="replaceable"><code>valeurmin</code></em> ou <em class="replaceable"><code>valeurmax</code></em>.
      </p></dd><dt><span class="term"><code class="literal">NO CYCLE</code></span></dt><dd><p>
       Si le mot clé optionnel <code class="literal">NO CYCLE</code> est spécifié, tout
       appel à <code class="function">nextval</code> alors que la séquence a atteint sa
       valeur maximale, dans le cas d'une séquence croissante, ou sa valeur
       minimale dans le cas contraire, retourne une erreur. Lorsque ni
       <code class="literal">CYCLE</code> ni <code class="literal">NO CYCLE</code> ne sont
       spécifiés, l'ancien comportement est préservé.
      </p></dd><dt><span class="term"><code class="literal">SET { LOGGED | UNLOGGED }</code></span></dt><dd><p>
       Cette clause change la séquence de non journalisée à journalisée et
       vice-versa (voir <a class="xref" href="sql-createsequence.html" title="CREATE SEQUENCE"><span class="refentrytitle">CREATE SEQUENCE</span></a>). Elle ne peut pas
       être utilisée avec une séquence temporaire.
      </p></dd><dt><span class="term"><code class="literal">OWNED BY</code> <em class="replaceable"><code>nom_table</code></em>.<em class="replaceable"><code>nom_colonne</code></em><br /></span><span class="term"><code class="literal">OWNED BY NONE</code></span></dt><dd><p>
       L'option <code class="literal">OWNED BY</code> permet d'associer la séquence à une
       colonne spécifique d'une table pour que cette séquence soit supprimée
       automatiquement si la colonne (ou la table complète) est supprimée. Si
       cette option est spécifiée, cette association remplacera toute ancienne
       association de cette séquence. La table indiquée doit avoir le même
       propriétaire et être dans le même schéma que la séquence. Indiquer
       <code class="literal">OWNED BY NONE</code> supprime toute association existante,
       rendant à la séquence son <span class="quote">« <span class="quote">autonomie</span> »</span>.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
       Le nom utilisateur du nouveau propriétaire de la séquence.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
       Le nouveau nom de la séquence.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schema</code></em></span></dt><dd><p>
       Le nouveau schéma de la séquence.
      </p></dd></dl></div><p>
  </p></div><div class="refsect1" id="id-1.9.3.30.7"><h2>Notes</h2><p>
   <code class="command">ALTER SEQUENCE</code> n'affecte pas immédiatement les résultats
   de <code class="function">nextval</code> pour les sessions, à l'exception de la
   session courante, qui ont préalloué (placé en cache) des valeurs de la
   séquence.  Elles épuisent les valeurs en cache avant de prendre en compte les
   modifications sur les paramètres de génération de la séquence. La session à
   l'origine de la commande est, quant à elle, immédiatement affectée.
  </p><p>
   <code class="command">ALTER SEQUENCE</code> ne modifie pas le statut
   <code class="function">currval</code> d'une séquence (avant
   <span class="productname">PostgreSQL</span> 8.3, c'était le cas quelque fois).
  </p><p>
   <code class="command">ALTER SEQUENCE</code> bloque les appels concurrents à
   <code class="function">nextval</code>, <code class="function">currval</code>,
   <code class="function">lastval</code>, et <code class="command">setval</code>.
  </p><p>
   Pour des raisons historiques, <code class="command">ALTER TABLE</code> peut aussi être
   utilisé avec les séquences, mais seules les variantes d'<code class="command">ALTER
   TABLE</code> autorisées pour les séquences sont équivalentes aux formes
   affichées ci-dessus.
  </p></div><div class="refsect1" id="id-1.9.3.30.8"><h2>Exemples</h2><p>
   Redémarrez la séquence <code class="literal">serial</code> à 105 :
   </p><pre class="programlisting">
ALTER SEQUENCE serial RESTART WITH 105;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.30.9"><h2>Compatibilité</h2><p>
   <code class="command">ALTER SEQUENCE</code> est conforme au standard
   <acronym class="acronym">SQL</acronym>, à l'exception des variantes <code class="literal">AS</code>,
   <code class="literal">START WITH</code>, <code class="literal">OWNED BY</code>, <code class="literal">OWNER
   TO</code>, <code class="literal">RENAME TO</code> et <code class="literal">SET SCHEMA</code>
   qui sont une extension <span class="productname">PostgreSQL</span>.
  </p></div><div class="refsect1" id="id-1.9.3.30.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createsequence.html" title="CREATE SEQUENCE"><span class="refentrytitle">CREATE SEQUENCE</span></a>, <a class="xref" href="sql-dropsequence.html" title="DROP SEQUENCE"><span class="refentrytitle">DROP SEQUENCE</span></a></span></div></div></div></body></html>