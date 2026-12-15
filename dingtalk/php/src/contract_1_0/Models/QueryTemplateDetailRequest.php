<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models;

use AlibabaCloud\Tea\Model;

class QueryTemplateDetailRequest extends Model
{
    /**
     * @description 企业ID（非必填，未传时从系统参数 orgId 转换获取）
     *
     * @var string
     */
    public $corpId;

    /**
     * @description 请求ID（非必填，用于链路追踪。未传时由服务端自动生成）
     *
     * @var string
     */
    public $requestId;

    /**
     * @description 模板 ID。
     *
     * This parameter is required.
     *
     * @var string
     */
    public $templateId;

    /**
     * @description 操作人userId（非必填，用于日志追踪）
     *
     * @var string
     */
    public $userId;
    protected $_name = [
        'corpId' => 'corpId',
        'requestId' => 'requestId',
        'templateId' => 'templateId',
        'userId' => 'userId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->corpId) {
            $res['corpId'] = $this->corpId;
        }
        if (null !== $this->requestId) {
            $res['requestId'] = $this->requestId;
        }
        if (null !== $this->templateId) {
            $res['templateId'] = $this->templateId;
        }
        if (null !== $this->userId) {
            $res['userId'] = $this->userId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return QueryTemplateDetailRequest
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['corpId'])) {
            $model->corpId = $map['corpId'];
        }
        if (isset($map['requestId'])) {
            $model->requestId = $map['requestId'];
        }
        if (isset($map['templateId'])) {
            $model->templateId = $map['templateId'];
        }
        if (isset($map['userId'])) {
            $model->userId = $map['userId'];
        }

        return $model;
    }
}
