<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>46.7. Sous-transactions explicites</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="plpython-database.html" title="46.6. Accès à la base de données" /><link rel="next" href="plpython-transactions.html" title="46.8. Gestion des transactions" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpython.html">PL/Python  --  Langage de procédures Python</a></span> » <span class="breadcrumb-node">Sous-transactions explicites</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plpython-database.html" title="46.6. Accès à la base de données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plpython.html" title="Chapitre 46. PL/Python  --  Langage de procédures Python">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plpython-transactions.html" title="46.8. Gestion des transactions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">46.6. Accès à la base de données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 46.8. Gestion des transactions</td></tr></table></div><div class="sect1" id="PLPYTHON-SUBTRANSACTION"><div class="titlepage"><div><div><h2 class="title" style="clear: both">46.7. Sous-transactions explicites <a href="#PLPYTHON-SUBTRANSACTION" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="plpython-subtransaction.html#PLPYTHON-SUBTRANSACTION-CONTEXT-MANAGERS">46.7.1. Gestionnaires de contexte de sous-transaction</a></span></dt></dl></div><p>
   La récupération d'erreurs causées par l'accès à la base de données,
   comme décrite dans <a class="xref" href="plpython-database.html#PLPYTHON-TRAPPING" title="46.6.2. Récupérer les erreurs">Section 46.6.2</a>, peut amener
   à une situation indésirable où certaines opérations réussissent
   avant qu'une d'entre elles échoue et, après récupération de cette
   erreur, les données sont laissées dans un état incohérent. PL/Python
   propose une solution à ce problème sous la forme de sous-transactions
   explicites.
  </p><div class="sect2" id="PLPYTHON-SUBTRANSACTION-CONTEXT-MANAGERS"><div class="titlepage"><div><div><h3 class="title">46.7.1. Gestionnaires de contexte de sous-transaction <a href="#PLPYTHON-SUBTRANSACTION-CONTEXT-MANAGERS" class="id_link">#</a></h3></div></div></div><p>
    Prenez en considération une fonction qui implémente un transfert
    entre deux comptes :
    </p><pre class="programlisting">
CREATE FUNCTION transfert_fonds() RETURNS void AS $$
try:
    plpy.execute("UPDATE comptes SET balance = balance - 100 WHERE nom = 'joe'")
    plpy.execute("UPDATE comptes SET balance = balance + 100 WHERE nom = 'mary'")
except plpy.SPIError as e:
    result = "erreur lors du transfert de fond : %s" % e.args
else:
    result = "fonds transféré correctement"
plan = plpy.prepare("INSERT INTO operations (resultat) VALUES ($1)", ["text"])
plpy.execute(plan, [result])
$$ LANGUAGE plpython3u;
    </pre><p>
    Si la deuxième instruction <code class="literal">UPDATE</code> se termine avec
    la levée d'une exception, cette fonction renverra l'erreur mais le
    résultat du premier <code class="literal">UPDATE</code> sera validé malgré
    tout. Autrement dit, les fonds auront été débités du compte de Joe
    mais ils n'auront pas été crédités sur le compte de Mary.
   </p><p>
    Pour éviter ce type de problèmes, vous pouvez intégrer vos appels à
    <code class="literal">plpy.execute</code> dans une sous-transaction explicite.
    Le module <code class="literal">plpy</code> fournit un objet d'aide à la gestion
    des sous-transactions explicites qui sont créées avec la fonction
    <code class="literal">plpy.subtransaction()</code>. Les objets créés par cette
    fonction implémentent l'<a class="ulink" href="https://docs.python.org/library/stdtypes.html#context-manager-types" target="_top">
     interface de gestion du contexte</a>. Nous pouvons réécrire notre
    fonction en utilisant les sous-transactions explicites :
    </p><pre class="programlisting">
CREATE FUNCTION transfert_fonds2() RETURNS void AS $$
try:
    with plpy.subtransaction():
        plpy.execute("UPDATE comptes SET balance = balance - 100 WHERE nom = 'joe'")
        plpy.execute("UPDATE comptes SET balance = balance + 100 WHERE nom = 'mary'")
except plpy.SPIError as e:
    result = "erreur lors du transfert de fond : %s" % e.args
else:
    result = "fonds transféré correctement"
plan = plpy.prepare("INSERT INTO operations (resultat) VALUES ($1)", ["text"])
plpy.execute(plan, [result])
$$ LANGUAGE plpython3u;
    </pre><p>
    Notez que l'utilisation de <code class="literal">try</code>/<code class="literal">catch</code>
    est toujours
    requis. Sinon, l'exception se propagerait en haut de la pile Python
    et causerait l'annulation de la fonction entière avec une erreur
    <span class="productname">PostgreSQL</span>, pour que la table
    <code class="literal">operations</code> ne contienne aucune des lignes insérées.
    Le gestionnaire de contexte des sous-transactions ne récupère pas les
    erreurs, il assure seulement que toutes les opérations de bases de
    données exécutées dans son cadre seront validées ou annulées de
    façon atomique. Une annulation d'un bloc de sous-transaction survient
    à la sortie de tout type d'exception, pas seulement celles causées
    par des erreurs venant de l'accès à la base de données. Une exception
    standard Python levée dans un bloc de sous-transaction explicite
    causerait aussi l'annulation de la sous-transaction.
   </p></div></div></div></body></html>