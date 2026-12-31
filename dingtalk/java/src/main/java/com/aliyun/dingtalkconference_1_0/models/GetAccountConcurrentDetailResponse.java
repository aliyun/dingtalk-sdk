// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetAccountConcurrentDetailResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public GetAccountConcurrentDetailResponseBody body;

    public static GetAccountConcurrentDetailResponse build(java.util.Map<String, ?> map) throws Exception {
        GetAccountConcurrentDetailResponse self = new GetAccountConcurrentDetailResponse();
        return TeaModel.build(map, self);
    }

    public GetAccountConcurrentDetailResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public GetAccountConcurrentDetailResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public GetAccountConcurrentDetailResponse setBody(GetAccountConcurrentDetailResponseBody body) {
        this.body = body;
        return this;
    }
    public GetAccountConcurrentDetailResponseBody getBody() {
        return this.body;
    }

}
