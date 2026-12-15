// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkbizfinance_2_0.models;

import com.aliyun.tea.*;

public class BatchQueryPaymentStatusForLinkResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public BatchQueryPaymentStatusForLinkResponseBody body;

    public static BatchQueryPaymentStatusForLinkResponse build(java.util.Map<String, ?> map) throws Exception {
        BatchQueryPaymentStatusForLinkResponse self = new BatchQueryPaymentStatusForLinkResponse();
        return TeaModel.build(map, self);
    }

    public BatchQueryPaymentStatusForLinkResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public BatchQueryPaymentStatusForLinkResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public BatchQueryPaymentStatusForLinkResponse setBody(BatchQueryPaymentStatusForLinkResponseBody body) {
        this.body = body;
        return this;
    }
    public BatchQueryPaymentStatusForLinkResponseBody getBody() {
        return this.body;
    }

}
