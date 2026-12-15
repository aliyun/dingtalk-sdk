// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchSetCustomReportLinesResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public BatchSetCustomReportLinesResponseBody body;

    public static BatchSetCustomReportLinesResponse build(java.util.Map<String, ?> map) throws Exception {
        BatchSetCustomReportLinesResponse self = new BatchSetCustomReportLinesResponse();
        return TeaModel.build(map, self);
    }

    public BatchSetCustomReportLinesResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public BatchSetCustomReportLinesResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public BatchSetCustomReportLinesResponse setBody(BatchSetCustomReportLinesResponseBody body) {
        this.body = body;
        return this;
    }
    public BatchSetCustomReportLinesResponseBody getBody() {
        return this.body;
    }

}
