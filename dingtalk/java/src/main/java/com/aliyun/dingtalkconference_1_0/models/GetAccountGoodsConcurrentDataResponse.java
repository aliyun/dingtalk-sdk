// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetAccountGoodsConcurrentDataResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public GetAccountGoodsConcurrentDataResponseBody body;

    public static GetAccountGoodsConcurrentDataResponse build(java.util.Map<String, ?> map) throws Exception {
        GetAccountGoodsConcurrentDataResponse self = new GetAccountGoodsConcurrentDataResponse();
        return TeaModel.build(map, self);
    }

    public GetAccountGoodsConcurrentDataResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public GetAccountGoodsConcurrentDataResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public GetAccountGoodsConcurrentDataResponse setBody(GetAccountGoodsConcurrentDataResponseBody body) {
        this.body = body;
        return this;
    }
    public GetAccountGoodsConcurrentDataResponseBody getBody() {
        return this.body;
    }

}
