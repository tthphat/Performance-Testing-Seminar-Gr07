/*
   Licensed to the Apache Software Foundation (ASF) under one or more
   contributor license agreements.  See the NOTICE file distributed with
   this work for additional information regarding copyright ownership.
   The ASF licenses this file to You under the Apache License, Version 2.0
   (the "License"); you may not use this file except in compliance with
   the License.  You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
*/
var showControllersOnly = false;
var seriesFilter = "";
var filtersOnlySampleSeries = true;

/*
 * Add header in statistics table to group metrics by category
 * format
 *
 */
function summaryTableHeader(header) {
    var newRow = header.insertRow(-1);
    newRow.className = "tablesorter-no-sort";
    var cell = document.createElement('th');
    cell.setAttribute("data-sorter", false);
    cell.colSpan = 1;
    cell.innerHTML = "Requests";
    newRow.appendChild(cell);

    cell = document.createElement('th');
    cell.setAttribute("data-sorter", false);
    cell.colSpan = 3;
    cell.innerHTML = "Executions";
    newRow.appendChild(cell);

    cell = document.createElement('th');
    cell.setAttribute("data-sorter", false);
    cell.colSpan = 7;
    cell.innerHTML = "Response Times (ms)";
    newRow.appendChild(cell);

    cell = document.createElement('th');
    cell.setAttribute("data-sorter", false);
    cell.colSpan = 1;
    cell.innerHTML = "Throughput";
    newRow.appendChild(cell);

    cell = document.createElement('th');
    cell.setAttribute("data-sorter", false);
    cell.colSpan = 2;
    cell.innerHTML = "Network (KB/sec)";
    newRow.appendChild(cell);
}

/*
 * Populates the table identified by id parameter with the specified data and
 * format
 *
 */
function createTable(table, info, formatter, defaultSorts, seriesIndex, headerCreator) {
    var tableRef = table[0];

    // Create header and populate it with data.titles array
    var header = tableRef.createTHead();

    // Call callback is available
    if(headerCreator) {
        headerCreator(header);
    }

    var newRow = header.insertRow(-1);
    for (var index = 0; index < info.titles.length; index++) {
        var cell = document.createElement('th');
        cell.innerHTML = info.titles[index];
        newRow.appendChild(cell);
    }

    var tBody;

    // Create overall body if defined
    if(info.overall){
        tBody = document.createElement('tbody');
        tBody.className = "tablesorter-no-sort";
        tableRef.appendChild(tBody);
        var newRow = tBody.insertRow(-1);
        var data = info.overall.data;
        for(var index=0;index < data.length; index++){
            var cell = newRow.insertCell(-1);
            cell.innerHTML = formatter ? formatter(index, data[index]): data[index];
        }
    }

    // Create regular body
    tBody = document.createElement('tbody');
    tableRef.appendChild(tBody);

    var regexp;
    if(seriesFilter) {
        regexp = new RegExp(seriesFilter, 'i');
    }
    // Populate body with data.items array
    for(var index=0; index < info.items.length; index++){
        var item = info.items[index];
        if((!regexp || filtersOnlySampleSeries && !info.supportsControllersDiscrimination || regexp.test(item.data[seriesIndex]))
                &&
                (!showControllersOnly || !info.supportsControllersDiscrimination || item.isController)){
            if(item.data.length > 0) {
                var newRow = tBody.insertRow(-1);
                for(var col=0; col < item.data.length; col++){
                    var cell = newRow.insertCell(-1);
                    cell.innerHTML = formatter ? formatter(col, item.data[col]) : item.data[col];
                }
            }
        }
    }

    // Add support of columns sort
    table.tablesorter({sortList : defaultSorts});
}

$(document).ready(function() {

    // Customize table sorter default options
    $.extend( $.tablesorter.defaults, {
        theme: 'blue',
        cssInfoBlock: "tablesorter-no-sort",
        widthFixed: true,
        widgets: ['zebra']
    });

    var data = {"OkPercent": 98.76754375688277, "KoPercent": 1.232456243117224};
    var dataset = [
        {
            "label" : "FAIL",
            "data" : data.KoPercent,
            "color" : "#FF6347"
        },
        {
            "label" : "PASS",
            "data" : data.OkPercent,
            "color" : "#9ACD32"
        }];
    $.plot($("#flot-requests-summary"), dataset, {
        series : {
            pie : {
                show : true,
                radius : 1,
                label : {
                    show : true,
                    radius : 3 / 4,
                    formatter : function(label, series) {
                        return '<div style="font-size:8pt;text-align:center;padding:2px;color:white;">'
                            + label
                            + '<br/>'
                            + Math.round10(series.percent, -2)
                            + '%</div>';
                    },
                    background : {
                        opacity : 0.5,
                        color : '#000'
                    }
                }
            }
        },
        legend : {
            show : true
        }
    });

    // Creates APDEX table
    createTable($("#apdexTable"), {"supportsControllersDiscrimination": true, "overall": {"data": [0.983106445793013, 500, 1500, "Total"], "isController": false}, "titles": ["Apdex", "T (Toleration threshold)", "F (Frustration threshold)", "Label"], "items": [{"data": [0.9829637641968632, 500, 1500, "POST /api/apply-coupon"], "isController": false}, {"data": [1.0, 500, 1500, "POST /api/login"], "isController": false}, {"data": [0.9837486457204767, 500, 1500, "POST /api/checkout"], "isController": false}, {"data": [0.9827120475418692, 500, 1500, "POST /api/cart"], "isController": false}, {"data": [0.9833468099033538, 500, 1500, "GET /api/products?search="], "isController": false}, {"data": [0.9829175704989154, 500, 1500, "GET /api/orders/my-orders"], "isController": false}, {"data": [0.982358653431161, 500, 1500, "GET /api/products/:id"], "isController": false}]}, function(index, item){
        switch(index){
            case 0:
                item = item.toFixed(3);
                break;
            case 1:
            case 2:
                item = formatDuration(item);
                break;
        }
        return item;
    }, [[0, 0]], 3);

    // Create statistics table
    createTable($("#statisticsTable"), {"supportsControllersDiscrimination": true, "overall": {"data": ["Total", 42679, 526, 1.232456243117224, 25.754399119004564, 2, 1092, 12.0, 41.0, 52.0, 87.0, 142.61988304093566, 78.08023639828738, 48.98780153508772], "isController": false}, "titles": ["Label", "#Samples", "FAIL", "Error %", "Average", "Min", "Max", "Median", "90th pct", "95th pct", "99th pct", "Transactions/s", "Received", "Sent"], "items": [{"data": ["POST /api/apply-coupon", 1849, 21, 1.1357490535424555, 30.16495402920488, 2, 1092, 11.0, 42.0, 58.0, 1013.0, 6.236571470974139, 2.403903670225684, 2.5059977776522295], "isController": false}, {"data": ["POST /api/login", 50, 0, 0.0, 10.4, 3, 78, 6.0, 24.39999999999999, 30.699999999999974, 78.0, 1.7300439431161552, 1.0417432571537317, 0.4771136811875022], "isController": false}, {"data": ["POST /api/checkout", 1846, 24, 1.3001083423618636, 39.12296858071504, 5, 1079, 29.0, 47.0, 57.649999999999864, 109.70999999999981, 6.236697185715734, 1.909346467574918, 2.5931117816480285], "isController": false}, {"data": ["POST /api/cart", 1851, 24, 1.2965964343598055, 18.653700702323057, 2, 1021, 7.0, 20.0, 30.0, 114.68000000000029, 6.237090301341429, 1.786422987856038, 2.5152095677925552], "isController": false}, {"data": ["GET /api/products?search=", 25971, 315, 1.212891301836664, 25.250972238265945, 2, 1075, 11.0, 37.0, 47.0, 94.0, 86.9179615728299, 38.07777984217652, 29.294904219684472], "isController": false}, {"data": ["GET /api/orders/my-orders", 1844, 22, 1.193058568329718, 24.969088937093286, 3, 1030, 9.0, 33.0, 43.0, 1008.6499999999999, 6.236703881705555, 20.607596142138675, 2.072379185000795], "isController": false}, {"data": ["GET /api/products/:id", 9268, 120, 1.294777729823047, 25.279671989641827, 2, 1044, 10.0, 36.0, 47.0, 264.5299999999679, 31.081584127867785, 13.604939646961766, 10.137506267124552], "isController": false}]}, function(index, item){
        switch(index){
            // Errors pct
            case 3:
                item = item.toFixed(2) + '%';
                break;
            // Mean
            case 4:
            // Mean
            case 7:
            // Median
            case 8:
            // Percentile 1
            case 9:
            // Percentile 2
            case 10:
            // Percentile 3
            case 11:
            // Throughput
            case 12:
            // Kbytes/s
            case 13:
            // Sent Kbytes/s
                item = item.toFixed(2);
                break;
        }
        return item;
    }, [[0, 0]], 0, summaryTableHeader);

    // Create error table
    createTable($("#errorsTable"), {"supportsControllersDiscrimination": false, "titles": ["Type of error", "Number of errors", "% in errors", "% in all samples"], "items": [{"data": ["Non HTTP response code: java.net.BindException/Non HTTP response message: Address already in use: getsockopt", 526, 100.0, 1.232456243117224], "isController": false}]}, function(index, item){
        switch(index){
            case 2:
            case 3:
                item = item.toFixed(2) + '%';
                break;
        }
        return item;
    }, [[1, 1]]);

        // Create top5 errors by sampler
    createTable($("#top5ErrorsBySamplerTable"), {"supportsControllersDiscrimination": false, "overall": {"data": ["Total", 42679, 526, "Non HTTP response code: java.net.BindException/Non HTTP response message: Address already in use: getsockopt", 526, "", "", "", "", "", "", "", ""], "isController": false}, "titles": ["Sample", "#Samples", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors"], "items": [{"data": ["POST /api/apply-coupon", 1849, 21, "Non HTTP response code: java.net.BindException/Non HTTP response message: Address already in use: getsockopt", 21, "", "", "", "", "", "", "", ""], "isController": false}, {"data": [], "isController": false}, {"data": ["POST /api/checkout", 1846, 24, "Non HTTP response code: java.net.BindException/Non HTTP response message: Address already in use: getsockopt", 24, "", "", "", "", "", "", "", ""], "isController": false}, {"data": ["POST /api/cart", 1851, 24, "Non HTTP response code: java.net.BindException/Non HTTP response message: Address already in use: getsockopt", 24, "", "", "", "", "", "", "", ""], "isController": false}, {"data": ["GET /api/products?search=", 25971, 315, "Non HTTP response code: java.net.BindException/Non HTTP response message: Address already in use: getsockopt", 315, "", "", "", "", "", "", "", ""], "isController": false}, {"data": ["GET /api/orders/my-orders", 1844, 22, "Non HTTP response code: java.net.BindException/Non HTTP response message: Address already in use: getsockopt", 22, "", "", "", "", "", "", "", ""], "isController": false}, {"data": ["GET /api/products/:id", 9268, 120, "Non HTTP response code: java.net.BindException/Non HTTP response message: Address already in use: getsockopt", 120, "", "", "", "", "", "", "", ""], "isController": false}]}, function(index, item){
        return item;
    }, [[0, 0]], 0);

});
