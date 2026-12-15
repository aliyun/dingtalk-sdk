<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models;

use AlibabaCloud\Tea\Model;

class QueryTemplatesRequest extends Model
{
    /**
     * @description 按模板主体 ID 筛选。
     *
     * @var string
     */
    public $companyId;

    /**
     * @description 按模板主体名称精确筛选。
     *
     * @var string
     */
    public $companyName;

    /**
     * @description 企业ID（非必填，未传时从系统参数 orgId 转换获取）
     *
     * @var string
     */
    public $corpId;

    /**
     * @description 页码，默认 1。
     *
     * @var int
     */
    public $pageNumber;

    /**
     * @description 每页数量，默认 20，范围 1 至 100。
     *
     * @var int
     */
    public $pageSize;

    /**
     * @description 请求ID（非必填，用于链路追踪。未传时由服务端自动生成）
     *
     * @var string
     */
    public $requestId;

    /**
     * @description 可选，按该 OA 员工 userId 对应人员的模板可见范围筛选；不传时不按人员筛选。
     *
     * @var string
     */
    public $userId;
    protected $_name = [
        'companyId' => 'companyId',
        'companyName' => 'companyName',
        'corpId' => 'corpId',
        'pageNumber' => 'pageNumber',
        'pageSize' => 'pageSize',
        'requestId' => 'requestId',
        'userId' => 'userId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->companyId) {
            $res['companyId'] = $this->companyId;
        }
        if (null !== $this->companyName) {
            $res['companyName'] = $this->companyName;
        }
        if (null !== $this->corpId) {
            $res['corpId'] = $this->corpId;
        }
        if (null !== $this->pageNumber) {
            $res['pageNumber'] = $this->pageNumber;
        }
        if (null !== $this->pageSize) {
            $res['pageSize'] = $this->pageSize;
        }
        if (null !== $this->requestId) {
            $res['requestId'] = $this->requestId;
        }
        if (null !== $this->userId) {
            $res['userId'] = $this->userId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return QueryTemplatesRequest
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['companyId'])) {
            $model->companyId = $map['companyId'];
        }
        if (isset($map['companyName'])) {
            $model->companyName = $map['companyName'];
        }
        if (isset($map['corpId'])) {
            $model->corpId = $map['corpId'];
        }
        if (isset($map['pageNumber'])) {
            $model->pageNumber = $map['pageNumber'];
        }
        if (isset($map['pageSize'])) {
            $model->pageSize = $map['pageSize'];
        }
        if (isset($map['requestId'])) {
            $model->requestId = $map['requestId'];
        }
        if (isset($map['userId'])) {
            $model->userId = $map['userId'];
        }

        return $model;
    }
}
