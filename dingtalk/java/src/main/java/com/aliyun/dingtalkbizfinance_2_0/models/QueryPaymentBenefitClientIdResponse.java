// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkbizfinance_2_0.models;

import com.aliyun.tea.*;

public class QueryPaymentBenefitClientIdResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public QueryPaymentBenefitClientIdResponseBody body;

    public static QueryPaymentBenefitClientIdResponse build(java.util.Map<String, ?> map) throws Exception {
        QueryPaymentBenefitClientIdResponse self = new QueryPaymentBenefitClientIdResponse();
        return TeaModel.build(map, self);
    }

    public QueryPaymentBenefitClientIdResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public QueryPaymentBenefitClientIdResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public QueryPaymentBenefitClientIdResponse setBody(QueryPaymentBenefitClientIdResponseBody body) {
        this.body = body;
        return this;
    }
    public QueryPaymentBenefitClientIdResponseBody getBody() {
        return this.body;
    }

}
