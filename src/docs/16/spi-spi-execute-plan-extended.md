<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>SPI_execute_plan_extended</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="spi-spi-execute-plan.html" title="SPI_execute_plan" /><link rel="next" href="spi-spi-execute-plan-with-paramlist.html" title="SPI_execute_plan_with_paramlist" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_execute_plan_extended</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-execute-plan.html" title="SPI_execute_plan">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-execute-plan-with-paramlist.html" title="SPI_execute_plan_with_paramlist">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_execute_plan </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_execute_plan_with_paramlist</td></tr></table></div><div class="refentry" id="SPI-SPI-EXECUTE-PLAN-EXTENDED"><div class="titlepage"></div><a id="id-1.8.12.8.16.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">SPI_execute_plan_extended</span></h2><p>SPI_execute_plan_extended — exécute une requête préparée par <code class="function">SPI_prepare</code></p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
int SPI_execute_plan_extended(SPIPlanPtr <em class="parameter"><code>plan</code></em>,
                              const SPIExecuteOptions * <em class="parameter"><code>options</code></em>)
</pre></div><div class="refsect1" id="id-1.8.12.8.16.5"><h2>Description</h2><p>
   <code class="function">SPI_execute_plan_extended</code> exécute une requête
   préparée par <code class="function">SPI_prepare</code> ou une similaire.
   La fonction est l'équivalent de <code class="function">SPI_execute_plan</code>,
   à l'exception que l'information sur les valeurs des paramètres passées à
   la requête est présentée différemment, et des options supplémentaires
   de contrôle d'exécution peuvent être fournies.
  </p><p>
   Les valeurs des paramètres de requêtes sont représentées par
   une structure <code class="literal">ParamListInfo</code>, ce qui est pratique pour
   fournir les valeurs qui sont déjà disponibles dans ce format. Des ensembles
   de paramètres dynamiques peuvent aussi être utilisées, à travers des fonctions
   d'accrochage spécifiées dans <code class="literal">ParamListInfo</code>.
  </p><p>
   De plus, au lieu de toujours accumuler les lignes de résultats dans une structure
   <code class="varname">SPI_tuptable</code>, les lignes peuvent être passées à un
   objet <code class="literal">DestReceiver</code> fourni par l'appelant au fur et à
   mesure de leur génération par l'exécuteur de requête. Ceci est particulièrement
   utile pour les requêtes qui peuvent générer de nombreuses lignes, comme les données
   peuvent être traitées au fur et à mesure au lieu d'être accumulées en mémoire.
  </p></div><div class="refsect1" id="id-1.8.12.8.16.6"><h2>Arguments</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SPIPlanPtr <em class="parameter"><code>plan</code></em></code></span></dt><dd><p>
      Expression préparée (retournée par <code class="function">SPI_prepare</code>)
     </p></dd><dt><span class="term"><code class="literal">const SPIExecuteOptions * <em class="parameter"><code>options</code></em></code></span></dt><dd><p>
      Structure contenant les arguments optionnels
     </p></dd></dl></div><p>
   Les appelants doivent toujours mettre l'entièreté de la structure
   <em class="parameter"><code>options</code></em> à zéro, puis remplir les champs nécessaires
   à affecter. Ceci assure une compatibilité ascendante du code, car tous les
   champs qui seront ajoutés à la structure dans le futur seront
   rétro-compatibles s'ils sont mis à zéro. Les champs de
   <em class="parameter"><code>options</code></em> actuellement disponbiles sont :
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">ParamListInfo <em class="parameter"><code>params</code></em></code></span></dt><dd><p>
      Structure de données contenant les types et valeurs des paramètres de
      requêtes ; NULL si aucun
     </p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>read_only</code></em></code></span></dt><dd><p><code class="literal">true</code> pour les exécutions en lecture seule</p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>no_snapshots</code></em></code></span></dt><dd><p>
      <code class="literal">true</code> autorise l'exécution non atomique des instructions
      CALL et DO (mais ce champ est ignoré jusqu'à ce que le
      drapeau <code class="symbol">SPI_OPT_NONATOMIC</code> soit passé à
      <code class="function">SPI_connect_ext</code>)
     </p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>must_return_tuples</code></em></code></span></dt><dd><p>
      si <code class="literal">true</code>, lève une erreur si la requête n'est pas d'un
      type qui renvoie des lignes (ceci n'interdit pas le cas où elle
      pourrait renvoyer zéro ligne)
     </p></dd><dt><span class="term"><code class="literal">uint64 <em class="parameter"><code>tcount</code></em></code></span></dt><dd><p>
      Nombre maximal de lignes à retourner ou <code class="literal">0</code> pour illimité
     </p></dd><dt><span class="term"><code class="literal">DestReceiver * <em class="parameter"><code>dest</code></em></code></span></dt><dd><p>
      L'objet <code class="literal">DestReceiver</code> qui va recevoir toutes les
      lignes émises par la requête ; si NULL, les lignes des résultats
      sont accumulées dans une structure <code class="varname">SPI_tuptable</code>,
      comme dans <code class="function">SPI_execute_plan</code>
     </p></dd><dt><span class="term"><code class="literal">ResourceOwner <em class="parameter"><code>owner</code></em></code></span></dt><dd><p>
      Le propriétaire de ressources qui va garder un compteur de référence sur
      le plan pendant qu'il est exécuté. Si NULL, CurrentResourceOwner est
      utilisé. Ce champ est ignoré pour les plans non sauvegardés, comme SPI
      n'acquiert pas de compteur de référence dessus.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.8.12.8.16.7"><h2>Valeur retournée</h2><p>
   La valeur retournée est la même que pour <code class="function">SPI_execute_plan</code>.
  </p><p>
   Quand <em class="parameter"><code>options-&gt;dest</code></em> est NULL,
   <code class="varname">SPI_processed</code> et <code class="varname">SPI_tuptable</code> sont
   affectés comme dans <code class="function">SPI_execute_plan</code>. Quand
   <em class="parameter"><code>options-&gt;dest</code></em> n'est pas NULL,
   <code class="varname">SPI_processed</code> est mis à zéro et
   <code class="varname">SPI_tuptable</code> est mis à NULL.  Si un comptage de lignes
   est requis, l'appellant de l'objet <code class="literal">DestReceiver</code> doit
   s'en charger.
  </p></div></div></div></body></html>