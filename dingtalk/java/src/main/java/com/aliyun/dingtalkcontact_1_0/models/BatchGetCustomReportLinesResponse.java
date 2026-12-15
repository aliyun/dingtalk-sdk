// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchGetCustomReportLinesResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public BatchGetCustomReportLinesResponseBody body;

    public static BatchGetCustomReportLinesResponse build(java.util.Map<String, ?> map) throws Exception {
        BatchGetCustomReportLinesResponse self = new BatchGetCustomReportLinesResponse();
        return TeaModel.build(map, self);
    }

    public BatchGetCustomReportLinesResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public BatchGetCustomReportLinesResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public BatchGetCustomReportLinesResponse setBody(BatchGetCustomReportLinesResponseBody body) {
        this.body = body;
        return this;
    }
    public BatchGetCustomReportLinesResponseBody getBody() {
        return this.body;
    }

}
