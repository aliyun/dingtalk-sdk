// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontract_1_0.models;

import com.aliyun.tea.*;

public class QueryTemplateDetailResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public QueryTemplateDetailResponseBody body;

    public static QueryTemplateDetailResponse build(java.util.Map<String, ?> map) throws Exception {
        QueryTemplateDetailResponse self = new QueryTemplateDetailResponse();
        return TeaModel.build(map, self);
    }

    public QueryTemplateDetailResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public QueryTemplateDetailResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public QueryTemplateDetailResponse setBody(QueryTemplateDetailResponseBody body) {
        this.body = body;
        return this;
    }
    public QueryTemplateDetailResponseBody getBody() {
        return this.body;
    }

}
